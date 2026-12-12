# -*- coding: utf-8 -*-
"""v3.3 通用 Steam 官方双口径元数据抓取器（题材无关）。

数据源：
1. store.steampowered.com/api/appdetails?appids=<id>&cc=cn&l=schinese
   官方 JSON：名称、类型、免费/国区原价/现价/折扣、简中支持、开发商/发行商、发售日、DLC 数、简介
2. store.steampowered.com/appreviewhistogram/<id>?l=all
   官方 JSON：全语言精确好评/差评计数 + 近 30 天评测 + SteamDB Rating + Wilson 95% 下界
3. store.steampowered.com/app/<id>/?cc=cn&l=schinese
   商店页 HTML（带年龄门禁 Cookie）：简中评测数与好评率、热门标签、AI 生成内容披露、抢先体验、个人资料受限

特性：
- 题材无关，支持任意候选 JSON（支持 {"candidates": [...]} / {"games": [...]} / {"rows": [...]} / [...]）
- 带年龄门禁 Cookie，避免 18+/成熟内容页面被重定向拦断
- 断点续跑单款缓存、并发抓取、礼貌退避重试
- 自动计算 SteamDB Rating、Wilson 下界与简中口碑分化差值（sc_vs_all_gap）

用法：
  python v3_steam_master.py --candidates data/candidates.json --output data/master.json
  python v3_steam_master.py --candidates master.json --output data/v3_master.json --workers 5
"""
import argparse
import concurrent.futures
import html as html_lib
import json
import math
import os
import re
import time
import urllib.request

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Cookie": "birthtime=568022401; lastagecheckage=1-January-1988; wants_mature_content=1",
}


def http_get(url, retries=3, timeout=15):
    last_err = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:
            last_err = e
            time.sleep(1.0 + attempt * 1.5)
    raise last_err


def clean_html(s):
    if not s:
        return ""
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</p>|</li>|</h\d>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html_lib.unescape(s)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in s.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def steamdb_rating(up, total):
    """SteamDB 贝叶斯加权评分算法（百分制）。"""
    if total <= 0:
        return 0.0
    p = up / total
    r = p - (p - 0.5) * (2.0 ** (-math.log10(total + 1)))
    return round(r * 100.0, 2)


def wilson_lower(up, total, z=1.96):
    """Wilson 95% 置信区间下界（百分制），小样本自动折减。"""
    if total <= 0:
        return 0.0
    p = up / total
    denom = 1.0 + z * z / total
    centre = p + z * z / (2.0 * total)
    margin = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * total)) / total)
    return round(((centre - margin) / denom) * 100.0, 2)


def parse_year(date_str):
    if not date_str:
        return None
    m = re.search(r"(20\d\d|19\d\d)", date_str)
    return int(m.group(1)) if m else None


def extract_appid(item):
    aid = item.get("appid")
    if aid is not None and str(aid).strip().isdigit():
        return str(aid).strip()
    for key in ("url", "shop", "steam_url"):
        val = item.get(key) or ""
        m = re.search(r"/app/(\d+)", str(val))
        if m:
            return m.group(1)
    return ""


def load_candidates(path):
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    if isinstance(raw, list):
        items = raw
    elif isinstance(raw, dict):
        items = (
            raw.get("candidates")
            or raw.get("games")
            or raw.get("rows")
            or []
        )
    else:
        raise ValueError(f"Unsupported candidates JSON structure in {path}")

    seen = set()
    cands = []
    for it in items:
        if isinstance(it, (int, str)) and str(it).strip().isdigit():
            aid = str(it).strip()
            it = {"appid": aid}
        elif isinstance(it, dict):
            aid = extract_appid(it)
        else:
            continue
        if not aid or aid in seen:
            continue
        seen.add(aid)
        cands.append({
            "appid": aid,
            "source": it.get("source", "candidates"),
            "orig_name": it.get("orig_name") or it.get("name") or "",
            "orig_tier": it.get("orig_tier"),
            "orig_score": it.get("orig_score") or it.get("score"),
        })
    return cands


def fetch_one(cand, cache_dir, refresh=False, sc_gap_threshold=-10.0):
    aid = str(cand["appid"])
    cache_file = os.path.join(cache_dir, f"{aid}.json")
    if not refresh and os.path.exists(cache_file):
        try:
            with open(cache_file, encoding="utf-8") as f:
                cached = json.load(f)
            if cached.get("fetch_ok"):
                return cached
        except Exception:
            pass

    rec = {
        "appid": aid,
        "url": f"https://store.steampowered.com/app/{aid}/",
        "source": cand.get("source", "candidates"),
        "orig_name": cand.get("orig_name", ""),
        "orig_tier": cand.get("orig_tier"),
        "orig_score": cand.get("orig_score"),
        "fetch_ok": False,
        "errors": [],
    }

    # 1. Official appdetails JSON
    try:
        raw = json.loads(
            http_get(f"https://store.steampowered.com/api/appdetails?appids={aid}&cc=cn&l=schinese")
        )
        entry = raw.get(aid, {})
        if not entry.get("success"):
            rec["errors"].append("appdetails_unsuccessful")
        else:
            d = entry["data"]
            rec["type"] = d.get("type", "")
            rec["name"] = d.get("name", cand.get("orig_name", ""))
            rec["is_free"] = bool(d.get("is_free", False))
            po = d.get("price_overview")
            if po:
                rec["price_initial_cny"] = round(po.get("initial", 0) / 100.0, 2)
                rec["price_final_cny"] = round(po.get("final", 0) / 100.0, 2)
                rec["discount_percent"] = int(po.get("discount_percent", 0))
            elif rec["is_free"]:
                rec["price_initial_cny"] = 0.0
                rec["price_final_cny"] = 0.0
                rec["discount_percent"] = 0
            else:
                rec["price_initial_cny"] = None
                rec["price_final_cny"] = None
                rec["discount_percent"] = 0

            langs = d.get("supported_languages") or ""
            rec["has_schinese"] = ("简体中文" in langs) or ("Simplified Chinese" in langs)
            rec["developers"] = d.get("developers") or []
            rec["publishers"] = d.get("publishers") or []
            rd = d.get("release_date") or {}
            rec["coming_soon"] = bool(rd.get("coming_soon", False))
            rec["release_date"] = rd.get("date", "")
            rec["release_year"] = parse_year(rec["release_date"])
            rec["dlc_count"] = len(d.get("dlc") or [])
            rec["platforms"] = d.get("platforms") or {}
            rec["genres"] = [g.get("description", "") for g in (d.get("genres") or [])]
            rec["short_description"] = clean_html(d.get("short_description", ""))
            rec["about_text"] = clean_html(d.get("about_the_game", ""))[:3000]
    except Exception as e:
        rec["errors"].append(f"appdetails_err:{str(e)[:80]}")

    # 2. Official appreviewhistogram JSON (ALL languages exact counts)
    try:
        h = json.loads(http_get(f"https://store.steampowered.com/appreviewhistogram/{aid}?l=all"))
        if h.get("success") == 1 and "results" in h:
            roll = h["results"].get("rollups") or []
            up = sum(x.get("recommendations_up", 0) for x in roll)
            dn = sum(x.get("recommendations_down", 0) for x in roll)
            tot = up + dn
            rec["all_up"] = up
            rec["all_down"] = dn
            rec["all_total"] = tot
            rec["all_pct"] = round(up * 100.0 / tot, 1) if tot > 0 else None
            rec["steamdb_rating"] = steamdb_rating(up, tot)
            rec["wilson_lower"] = wilson_lower(up, tot)

            recent = h["results"].get("recent") or []
            rup = sum(x.get("recommendations_up", 0) for x in recent)
            rdn = sum(x.get("recommendations_down", 0) for x in recent)
            rtot = rup + rdn
            rec["recent_total"] = rtot
            rec["recent_pct"] = round(rup * 100.0 / rtot, 1) if rtot > 0 else None
        else:
            rec["errors"].append("histogram_empty")
    except Exception as e:
        rec["errors"].append(f"histogram_err:{str(e)[:80]}")

    # 3. Store page (CN/SC) for SC-specific review score, tags, AI disclosure, EA, Profile Limited
    try:
        page = http_get(f"https://store.steampowered.com/app/{aid}/?cc=cn&l=schinese")
        rec["is_early_access"] = ("抢先体验游戏" in page) or ("early_access_header" in page)
        rec["profile_limited"] = ("个人资料功能受限" in page) or ("Steam 正在了解该游戏" in page)

        if "AI 生成内容披露" in page:
            rec["has_ai_disclosure"] = True
            m_ai = re.search(
                r"开发者对其游戏如何使用 AI 生成内容的描述如下：.*?(?:<i>|<p>)(.*?)(?:</i>|</p>)",
                page,
                re.S,
            )
            rec["ai_disclosure_text"] = (
                clean_html(m_ai.group(1))[:300] if m_ai else "商店页标注了 AI 生成内容披露"
            )
        else:
            rec["has_ai_disclosure"] = False
            rec["ai_disclosure_text"] = ""

        tags = re.findall(r'class="app_tag"[^>]*>\s*([^<]+?)\s*</a>', page)
        rec["tags"] = [html_lib.unescape(t.strip()) for t in tags[:10]]

        sc_m = re.search(r"简体中文评测.*?([\d,]+)\s*篇用户评测中有\s*(\d+)%\s*为好评", page, re.S)
        if sc_m:
            rec["sc_total"] = int(sc_m.group(1).replace(",", ""))
            rec["sc_pct"] = float(sc_m.group(2))
        else:
            rec["sc_total"] = None
            rec["sc_pct"] = None
    except Exception as e:
        rec["errors"].append(f"store_err:{str(e)[:80]}")

    rec["fetch_ok"] = bool(rec.get("name") and rec.get("all_total") is not None)
    rec["fetched_at"] = time.strftime("%Y-%m-%d")

    # Language score divergence alert (SC vs All-Language)
    if rec.get("sc_pct") is not None and rec.get("all_pct") is not None:
        gap = round(rec["sc_pct"] - rec["all_pct"], 1)
        rec["sc_vs_all_gap"] = gap
        rec["sc_divergence_alert"] = gap <= sc_gap_threshold
    else:
        rec["sc_vs_all_gap"] = None
        rec["sc_divergence_alert"] = False

    os.makedirs(cache_dir, exist_ok=True)
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(rec, f, ensure_ascii=False, indent=2)
    return rec


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    default_data = os.path.join(os.path.dirname(here), "data")

    ap = argparse.ArgumentParser(description="Steam 官方双口径元数据抓取器（v3.3）")
    ap.add_argument(
        "--candidates",
        default=os.path.join(default_data, "candidates.json"),
        help="候选游戏 JSON 路径（支持 candidates/games/rows/list 结构）",
    )
    ap.add_argument(
        "--output",
        default=os.path.join(default_data, "master_v3.json"),
        help="输出主数据 JSON 路径",
    )
    ap.add_argument(
        "--cache-dir",
        default="",
        help="单款缓存目录（默认输出目录下的 _cache_meta）",
    )
    ap.add_argument("--workers", type=int, default=5, help="并发线程数（默认 5）")
    ap.add_argument(
        "--sc-gap-threshold",
        type=float,
        default=-10.0,
        help="简中分化预警阈值（默认 -10.0，表示简中低于全语言 ≥10 个百分点）",
    )
    ap.add_argument("--refresh", action="store_true", help="忽略本地缓存强制重抓")
    args = ap.parse_args()

    out_path = os.path.abspath(args.output)
    cache_dir = os.path.abspath(args.cache_dir) if args.cache_dir else os.path.join(
        os.path.dirname(out_path), "_cache_meta"
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    os.makedirs(cache_dir, exist_ok=True)

    cands = load_candidates(args.candidates)
    print(f"Loaded {len(cands)} unique candidates from {args.candidates}", flush=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [
            ex.submit(fetch_one, c, cache_dir, args.refresh, args.sc_gap_threshold)
            for c in cands
        ]
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            results.append(fut.result())
            if i % 15 == 0 or i == len(cands):
                ok = sum(1 for x in results if x["fetch_ok"])
                print(f"Progress: {i}/{len(cands)} (ok={ok})", flush=True)

    results.sort(key=lambda x: (-(x.get("steamdb_rating") or 0), -(x.get("all_total") or 0)))
    div_cnt = sum(1 for x in results if x.get("sc_divergence_alert"))
    out = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source_candidates": os.path.abspath(args.candidates),
        "total": len(results),
        "ok_count": sum(1 for x in results if x["fetch_ok"]),
        "sc_divergence_count": div_cnt,
        "games": results,
    }
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(
        f"Saved {out_path}: {out['ok_count']}/{out['total']} OK, "
        f"sc_divergence_alerts={div_cnt}"
    )


if __name__ == "__main__":
    main()
