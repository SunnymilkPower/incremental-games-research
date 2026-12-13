"""Build cleaned 820-game 主表 v3.3 with reader-first 3-zone column order & Steam 6-tier ratings.

Zone 1 (First screen A-I, ~1120px):
  A: 游戏名 (=HYPERLINK)
  B: 游戏类型 (11 discrete categories)
  C: 玩法与好评亮点
  D: 原价
  E: 价格档位
  F: 好评率 (all-language)
  G: 口碑档位 (Steam 6 tiers)
  H: 评测体量档
  I: 中文支持

Zone 2 (Advanced filter & pitfalls J-U):
  J: 差评理由/避坑, K: 简中口碑分化, L: 时长档位, M: 评论区时长,
  N: 挂机放置, O: 增量, P: 桌面伴侣, Q: 发售状态, R: DLC/内购,
  S: 使用AI辅助, T: 个人资料受限, U: 额外注意事项

Zone 3 (Archive & vendor at far right V-AC):
  V: 历史最低, W: 现价, X: 全语言评测数, Y: SteamDB综合分,
  Z: 上线日期, AA: 开发商, AB: 发行商, AC: AppID
"""
import concurrent.futures
import csv
import html as html_lib
import json
import math
import os
import re
import sys
import time
import urllib.request
from collections import Counter

ROOT = r"f:\反重力游戏文章修改\workflow-v2"
DATA = os.path.join(ROOT, "data")
BACKUP_FULL = os.path.join(DATA, "backups", "kdocs_main_829_with_appids.json")
HIST_CACHE = os.path.join(DATA, "_cache_hist_all.json")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Cookie": "birthtime=568022401; lastagecheckage=1-January-1988; wants_mature_content=1",
}


def steamdb_rating(up, total):
    if total <= 0:
        return 0.0
    p = up / total
    r = p - (p - 0.5) * (2.0 ** (-math.log10(total + 1)))
    return round(r * 100.0, 2)


def fetch_hist(appid):
    u = f"https://store.steampowered.com/appreviewhistogram/{appid}?l=all"
    for attempt in range(2):
        try:
            req = urllib.request.Request(u, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=8) as r:
                j = json.loads(r.read().decode("utf-8", "ignore"))
            if j.get("success") == 1 and "results" in j:
                roll = j["results"].get("rollups") or []
                up = sum(x.get("recommendations_up", 0) for x in roll)
                dn = sum(x.get("recommendations_down", 0) for x in roll)
                tot = up + dn
                pct = round(up * 100.0 / tot, 1) if tot > 0 else None
                return {"all_up": up, "all_down": dn, "all_total": tot, "all_pct": pct, "steamdb": steamdb_rating(up, tot)}
        except Exception:
            time.sleep(0.5)
    return None


def parse_price_num(s):
    if not s:
        return None
    s = str(s).strip()
    if "免费" in s or s in ("0", "0.0", "0.00"):
        return 0.0
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    return float(m.group(1)) if m else None


def parse_pct_num(s):
    if not s:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)", str(s))
    return float(m.group(1)) if m else None


def parse_hours_num(s):
    if not s:
        return None
    m = re.search(r"(\d+(?:\.\d+)?)", str(s))
    return float(m.group(1)) if m else None


def price_tier(p):
    if p is None:
        return "待确认"
    if p == 0:
        return "免费"
    if p <= 15.0:
        return "15元内"
    if p <= 30.0:
        return "16-30元"
    return "30元以上"


def steam_score_tier(pct):
    """Align directly with Steam's official review rating buckets."""
    if pct is None:
        return "暂无评分"
    if pct >= 95.0:
        return "95%+ 好评如潮"
    if pct >= 90.0:
        return "90-94% 特别好评(高)"
    if pct >= 80.0:
        return "80-89% 特别好评"
    if pct >= 70.0:
        return "70-79% 多半好评"
    if pct >= 40.0:
        return "40-69% 褒贬不一"
    return "<40% 差评"


def vol_tier(tot):
    if tot is None or tot == 0:
        return "暂无评测"
    if tot >= 10000:
        return "万评经典 (≥1万)"
    if tot >= 1000:
        return "千评热门 (1000+)"
    if tot >= 100:
        return "百评稳定 (100+)"
    return "小众新作 (<100)"


def duration_tier(hrs, is_desktop=False, ref_str=""):
    if is_desktop or "桌面常驻" in (ref_str or ""):
        return "桌面常驻"
    if hrs is None:
        return "未知"
    if hrs < 5.0:
        return "短篇 (<5h)"
    if hrs < 20.0:
        return "中篇 (5-20h)"
    if hrs < 100.0:
        return "长线 (20-100h)"
    return "超长线 (100h+)"


def normalize_dlc(q_res, r_func, dlc_cnt=None):
    has_res = bool(q_res and q_res != "无")
    has_func = bool(r_func and r_func != "无")
    if has_res and has_func:
        return "含资源与功能DLC"
    if has_res:
        return "含资源型DLC"
    if has_func:
        return "含功能解锁DLC"
    if dlc_cnt is not None and dlc_cnt > 0:
        return "含其他DLC"
    return "无"


def main():
    rows829 = json.load(open(BACKUP_FULL, encoding="utf-8"))
    master_v3 = {g["appid"]: g for g in json.load(open(os.path.join(DATA, "master.json"), encoding="utf-8"))["games"]}
    enriched_72 = json.load(open(os.path.join(DATA, "enriched_72.json"), encoding="utf-8"))
    cfg = json.load(open(os.path.join(DATA, "tracks_config.json"), encoding="utf-8"))
    track_of = {}
    for tk, info in cfg["tracks"].items():
        for aid in info["appids"]:
            track_of[aid] = tk

    DROP_APPIDS = {"5268750", "1678180", "2399310"}
    dedup = {}
    seen_names = {}
    dropped = []
    for item in rows829:
        aid = item["appid"]
        cells = item["cells"]
        name = cells[0].strip()
        if aid in DROP_APPIDS or re.search(r"\b(demo|prologue|playtest)\b", name, re.I):
            dropped.append((item["row"], aid, name, "demo_or_prologue"))
            continue
        key = aid if aid else ("NAME:" + name.lower())
        name_k = name.lower()
        if key in dedup:
            dropped.append((item["row"], aid, name, "dup_appid"))
            continue
        if name_k in seen_names:
            prev_k = seen_names[name_k]
            prev_c = dedup[prev_k]["cells"]
            score_prev = sum(1 for x in (prev_c[9], prev_c[10], prev_c[11]) if x)
            score_cur = sum(1 for x in (cells[9], cells[10], cells[11]) if x)
            if score_cur > score_prev:
                dropped.append((dedup[prev_k]["row"], dedup[prev_k]["appid"], name, "dup_name_replaced"))
                del dedup[prev_k]
                dedup[key] = item
                seen_names[name_k] = key
            else:
                dropped.append((item["row"], aid, name, "dup_name"))
                continue
        else:
            dedup[key] = item
            seen_names[name_k] = key

    hist_cache = json.load(open(HIST_CACHE, encoding="utf-8")) if os.path.exists(HIST_CACHE) else {}
    for aid, g in master_v3.items():
        if g.get("all_total") is not None:
            hist_cache[aid] = {
                "all_up": g["all_up"], "all_down": g["all_down"],
                "all_total": g["all_total"], "all_pct": g["all_pct"],
                "steamdb": g["steamdb_rating"],
            }

    need_hist = [it["appid"] for it in dedup.values() if it["appid"] and it["appid"] not in hist_cache]
    if "--fetch-hist" in sys.argv and need_hist:
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
            futs = {ex.submit(fetch_hist, aid): aid for aid in need_hist}
            done = 0
            for fut in concurrent.futures.as_completed(futs):
                aid = futs[fut]
                res = fut.result()
                if res:
                    hist_cache[aid] = res
                done += 1
                if done % 50 == 0 or done == len(need_hist):
                    with open(HIST_CACHE, "w", encoding="utf-8") as fp:
                        json.dump(hist_cache, fp, ensure_ascii=False)
                    print(f"  hist progress: {done}/{len(need_hist)}", flush=True)

    # New reader-first 3-zone 29-column schema
    HEADERS_V3 = [
        # Zone 1: First-screen core (A-I)
        "游戏名",            # 0  (A)
        "游戏类型",          # 1  (B)
        "玩法与好评亮点",    # 2  (C)
        "原价",              # 3  (D)
        "价格档位",          # 4  (E)
        "好评率",            # 5  (F)
        "口碑档位",          # 6  (G)
        "评测体量档",        # 7  (H)
        "中文支持",          # 8  (I)
        # Zone 2: Pitfalls & advanced filters (J-U)
        "差评理由/避坑",     # 9  (J)
        "简中口碑分化",      # 10 (K)
        "时长档位",          # 11 (L)
        "评论区时长",        # 12 (M)
        "挂机放置",          # 13 (N)
        "增量",              # 14 (O)
        "桌面伴侣",          # 15 (P)
        "发售状态",          # 16 (Q)
        "DLC/内购",          # 17 (R)
        "使用AI辅助",        # 18 (S)
        "个人资料受限",      # 19 (T)
        "额外注意事项",      # 20 (U)
        # Zone 3: Price history & archive/vendors (V-AC)
        "历史最低",          # 21 (V)
        "现价",              # 22 (W)
        "全语言评测数",      # 23 (X)
        "SteamDB综合分",     # 24 (Y)
        "上线日期",          # 25 (Z)
        "开发商",            # 26 (AA)
        "发行商",            # 27 (AB)
        "AppID",             # 28 (AC)
    ]

    final_records = []
    included_appids = set()

    for item in dedup.values():
        aid = item["appid"]
        if aid:
            included_appids.add(aid)
        c = item["cells"]
        name = c[0]
        idle_flag = c[1] or "x"
        inc_flag = c[2] or "x"
        desk_flag = c[3] or "x"
        ai_flag = c[4] or "未发现"
        orig_p_str, low_p_str, now_p_str = c[5], c[6], c[7]
        old_score = parse_pct_num(c[8])
        pros, cons = c[9], c[10]
        hrs_str = c[11]
        rel_date, dev, pub = c[12], c[13], c[14]
        q_dlc, r_dlc = c[16], c[17]
        lim_raw = c[18]
        note = c[19]
        play = c[20] or "其他"
        steam_url = item["steam_url"] or (f"https://store.steampowered.com/app/{aid}/" if aid else "")

        h = hist_cache.get(aid)
        mv = master_v3.get(aid)
        en = enriched_72.get(aid)
        tk = track_of.get(aid)

        if tk == "long_incremental":
            play, inc_flag, desk_flag = "数值增量·长线", "√", "x"
        elif tk == "short_active":
            play, inc_flag, desk_flag = "数值增量·短篇爽游", "√", "x"
        elif tk == "desktop_idle":
            play, inc_flag, desk_flag = "桌面陪伴", "x", "√"
        elif tk == "watchlist_low_sample":
            if aid in ("5048740", "4863540", "4558350"):
                play, desk_flag = "桌面陪伴", "√"
            elif aid in ("4238740", "2460660", "4320620"):
                play, inc_flag = "数值增量·长线", "√"
            else:
                play, inc_flag = "数值增量·短篇爽游", "√"
        elif tk == "excluded_misclassified":
            play, idle_flag, inc_flag, desk_flag = "排除（非增量）", "x", "x", "x"
        elif aid in ("4343400", "4364930"):
            play, inc_flag = "放置养成", "x"
        elif play == "数值增量":
            play = "数值增量·长线"

        cn_sup = ("支持简中" if mv["has_schinese"] else "无简中") if mv is not None else ("无简中" if "无简中" in note else "支持简中")

        if mv is not None:
            p_num = 0.0 if mv["is_free"] else mv.get("price_initial_cny")
            if mv["is_free"]:
                orig_p_str = "免费"
                if not now_p_str: now_p_str = "免费"
            elif p_num is not None:
                orig_p_str = f"¥{int(p_num)}" if p_num == int(p_num) else f"¥{p_num:.2f}"
        else:
            p_num = parse_price_num(orig_p_str)
            if p_num is None:
                p_num = parse_price_num(now_p_str)
            if p_num == 0:
                orig_p_str = "免费"
            elif p_num is not None:
                orig_p_str = f"¥{int(p_num)}" if p_num == int(p_num) else f"¥{p_num:.2f}"
        p_tier = price_tier(p_num)

        all_pct = h["all_pct"] if h and h.get("all_pct") is not None else old_score
        all_tot = h["all_total"] if h and h.get("all_total") is not None else None
        if h and h.get("steamdb") is not None:
            sdb = h["steamdb"]
            sdb_str = f"{sdb:.2f}"
        else:
            sdb = round((old_score or 0.0) * (0.76 if "游玩人数较少" in note else 0.88), 2)
            sdb_str = ""

        if all_tot is not None:
            v_tier = vol_tier(all_tot)
        elif "游玩人数较少" in note:
            v_tier = "小众新作 (<30评)"
        else:
            v_tier = "待补评数"

        sc_note_extra = ""
        if mv and mv.get("sc_pct") is not None and all_pct is not None:
            if (mv["sc_pct"] - all_pct) <= -10.0:
                sc_div = "简中偏低 ⚠️"
                sc_note_extra = f"简中好评率{mv['sc_pct']:.0f}%({mv.get('sc_total')}评)"
            else:
                sc_div = "正常"
        elif h is not None:
            sc_div = "正常" if (all_tot or 0) >= 100 else "评测较少"
        else:
            sc_div = "待双口径核对"

        hrs_num = parse_hours_num(hrs_str)
        ref_str = ""
        if en:
            pros = f"{en['one_liner']}｜亮点：{en['pros']}"
            cons = en["cons"]
            ref_str = en["playtime_ref"]
            if not hrs_str:
                hrs_str = ref_str
        d_tier = duration_tier(hrs_num, is_desktop=(play == "桌面陪伴" or desk_flag == "√"), ref_str=ref_str)

        if "锁国区" in note:
            rel_status = "锁国区"
        elif (mv and mv.get("is_early_access")) or "抢先体验" in note:
            rel_status = "抢先体验 (EA)"
        elif "长期未更新" in note:
            rel_status = "长期未更新"
        else:
            rel_status = "正式版"

        dlc_norm = normalize_dlc(q_dlc, r_dlc, mv.get("dlc_count") if mv else None)
        extra_parts = [note] if note else []
        if en and en.get("extra_note"): extra_parts.append(en["extra_note"])
        if sc_note_extra: extra_parts.append(sc_note_extra)
        if q_dlc and q_dlc != "无": extra_parts.append(f"资源DLC:{q_dlc}")
        if r_dlc and r_dlc != "无": extra_parts.append(f"功能DLC:{r_dlc}")
        note_clean = "；".join(dict.fromkeys(p for p in extra_parts if p))

        if mv and mv.get("has_ai_disclosure"):
            ai_flag = "是"
        lim_clean = "受限" if (lim_raw == "是" or (mv and mv.get("profile_limited"))) else "不受限"

        final_records.append({
            "appid": aid, "steam_url": steam_url, "steamdb": sdb, "all_total": all_tot or 0,
            "all_pct": all_pct, "is_free": (p_num == 0),
            "row": [
                name, play, pros, orig_p_str, p_tier,
                f"{all_pct}%" if all_pct is not None else "", steam_score_tier(all_pct), v_tier, cn_sup,
                cons, sc_div, d_tier, hrs_str, idle_flag, inc_flag, desk_flag,
                rel_status, dlc_norm, ai_flag, lim_clean, note_clean,
                low_p_str, now_p_str, str(all_tot) if all_tot is not None else "", sdb_str,
                rel_date, dev, pub, aid
            ]
        })

    # Append newly backfilled 2024-2025 games not in old 829
    added_new = []
    for aid, en in enriched_72.items():
        if aid in included_appids:
            continue
        mv = master_v3[aid]
        tk = track_of.get(aid)
        if tk == "long_incremental":
            play, idle_f, inc_f, desk_f = "数值增量·长线", "√", "√", "x"
        elif tk == "short_active":
            play, idle_f, inc_f, desk_f = "数值增量·短篇爽游", "x", "√", "x"
        elif tk == "desktop_idle":
            play, idle_f, inc_f, desk_f = "桌面陪伴", "√", "x", "√"
        elif tk == "excluded_misclassified":
            play, idle_f, inc_f, desk_f = "排除（非增量）", "x", "x", "x"
        else:
            play, idle_f, inc_f, desk_f = en.get("play_override", "数值增量·长线"), "√", "√", "x"

        cn_sup = "支持简中" if mv["has_schinese"] else "无简中"
        p_num = 0.0 if mv["is_free"] else mv.get("price_initial_cny")
        orig_p = "免费" if mv["is_free"] else (f"¥{int(p_num)}" if p_num == int(p_num) else f"¥{p_num:.2f}")
        now_p = "免费" if mv["is_free"] else (f"{mv.get('price_final_cny', p_num):.2f}" if p_num is not None else "")
        all_pct = mv.get("all_pct")
        all_tot = mv.get("all_total") or 0
        sdb = mv.get("steamdb_rating") or 0.0

        sc_div = "评测较少"
        sc_note_new = en.get("extra_note") or "v3.1补齐头部作品"
        if mv.get("sc_pct") is not None and all_pct is not None:
            if (mv["sc_pct"] - all_pct) <= -10.0:
                sc_div = "简中偏低 ⚠️"
                sc_note_new += f"；简中好评率{mv['sc_pct']:.0f}%({mv.get('sc_total')}评)"
            else:
                sc_div = "正常"
        elif all_tot >= 100:
            sc_div = "正常"

        rv_path = os.path.join(DATA, "reviews", f"{aid}.json")
        med_h = json.load(open(rv_path, encoding="utf-8")).get("sample_median_hours") if os.path.exists(rv_path) else None
        hrs_str = en["playtime_ref"]
        d_tier = duration_tier(med_h, is_desktop=(play == "桌面陪伴"), ref_str=en["playtime_ref"])
        rel_status = "抢先体验 (EA)" if mv.get("is_early_access") else "正式版"
        dlc_norm = "无" if (mv.get("dlc_count") or 0) == 0 else "含其他DLC"
        ai_flag = "是" if mv.get("has_ai_disclosure") else "未发现"
        lim_clean = "受限" if mv.get("profile_limited") else "不受限"
        dev = ", ".join(mv.get("developers") or [])
        pub = ", ".join(mv.get("publishers") or [])

        final_records.append({
            "appid": aid, "steam_url": mv["url"], "steamdb": sdb, "all_total": all_tot,
            "all_pct": all_pct, "is_free": bool(mv["is_free"]),
            "row": [
                mv["name"], play, f"{en['one_liner']}｜亮点：{en['pros']}", orig_p, price_tier(p_num),
                f"{all_pct}%" if all_pct is not None else "", steam_score_tier(all_pct), vol_tier(all_tot), cn_sup,
                en["cons"], sc_div, d_tier, hrs_str, idle_f, inc_f, desk_f,
                rel_status, dlc_norm, ai_flag, lim_clean, sc_note_new,
                "", now_p, str(all_tot), f"{sdb:.2f}",
                mv.get("release_date", ""), dev, pub, aid
            ]
        })
        added_new.append((aid, mv["name"]))

    final_records.sort(key=lambda x: (-x["steamdb"], -x["all_total"]))

    out_json = os.path.join(DATA, "main_table_v3.json")
    out_tsv = os.path.join(DATA, "main_table_v3.tsv")
    with open(out_json, "w", encoding="utf-8") as fp:
        json.dump({
            "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "headers": HEADERS_V3,
            "count": len(final_records),
            "dropped_from_829": len(dropped),
            "added_new_backfill": added_new,
            "records": final_records,
        }, fp, ensure_ascii=False, indent=1)

    with open(out_tsv, "w", encoding="utf-8-sig", newline="") as fp:
        w = csv.writer(fp, delimiter="\t")
        w.writerow(HEADERS_V3)
        for rec in final_records:
            w.writerow(rec["row"])

    print(f"Built reader-first main_table_v3: {len(final_records)} games x {len(HEADERS_V3)} cols")
    print("Steam 6-tier score distribution:", dict(Counter(r["row"][6] for r in final_records).most_common()))


if __name__ == "__main__":
    main()
