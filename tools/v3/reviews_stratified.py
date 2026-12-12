# -*- coding: utf-8 -*-
"""v3.3 通用 Steam 分层评论采样器（10 好评 + 8 差评，题材无关）。

特性：
- 使用标准库 HTMLParser 解析 steamcommunity.com/app/<id>/positivereviews/ 与 negativereviews/
- 干净剥离嵌套徽章 div（抢先体验版本评测、免费获取、发帖日期、退款标记、奖励容器），
  彻底避免正则非贪婪匹配在嵌套 div 处提前截断正文的问题
- 简中优先（filterLanguage=schinese），不足配额自动回退补充英文（filterLanguage=english）
- 自动计算样本玩家时长中位数（sample_median_hours）
- 断点续跑、并发抓取、支持自定义配额与好评率门槛

用法：
  python v3_reviews_stratified.py --master data/master_v3.json --out-dir data/reviews
  python v3_reviews_stratified.py --master data/master_v3.json --pos 10 --neg 8 --min-pct 80
"""
import argparse
import concurrent.futures
import json
import os
import re
import statistics
import time
import urllib.request
from html.parser import HTMLParser

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0.0.0 Safari/537.36"
    ),
    "Cookie": "birthtime=568022401; lastagecheckage=1-January-1988; wants_mature_content=1",
}

SKIP_DIV_CLASSES = {
    "date_posted",
    "received_compensation",
    "early_access_review",
    "refunded",
    "review_award_ctn",
}

PLACEHOLDER_PATTERNS = [
    r"^抢先体验版本评测$",
    r"^免费获取的产品$",
    r"^Early Access Review$",
    r"^Product received for free$",
]


class ReviewCardParser(HTMLParser):
    """解析 Steam 社区评测卡片，忽略嵌套徽章 div，保留真实正文与游玩时长。"""

    def __init__(self):
        super().__init__()
        self.cards = []
        self._in_card = False
        self._card_depth = 0
        self._in_text = False
        self._text_depth = 0
        self._skip_depth = 0
        self._in_hours = False
        self._cur = None

    def handle_starttag(self, tag, attrs):
        attrd = dict(attrs)
        cls = set((attrd.get("class") or "").split())

        if tag == "div" and "apphub_Card" in cls and "modalContentLink" in cls:
            self._in_card = True
            self._card_depth = 1
            self._cur = {"hours": None, "text_parts": []}
            return

        if not self._in_card:
            return

        if tag == "div":
            self._card_depth += 1

        if tag == "div" and "hours" in cls:
            self._in_hours = True
            return

        if tag == "div" and "apphub_CardTextContent" in cls:
            self._in_text = True
            self._text_depth = 1
            return

        if self._in_text:
            if tag == "div":
                self._text_depth += 1
                if self._skip_depth > 0:
                    self._skip_depth += 1
                elif cls & SKIP_DIV_CLASSES:
                    self._skip_depth = 1
            elif tag == "br" and self._skip_depth == 0:
                self._cur["text_parts"].append("\n")

    def handle_endtag(self, tag):
        if not self._in_card:
            return

        if self._in_hours and tag == "div":
            self._in_hours = False

        if self._in_text and tag == "div":
            if self._skip_depth > 0:
                self._skip_depth -= 1
            self._text_depth -= 1
            if self._text_depth <= 0:
                self._in_text = False
                self._skip_depth = 0

        if tag == "div":
            self._card_depth -= 1
            if self._card_depth <= 0:
                txt = "".join(self._cur["text_parts"])
                txt = re.sub(r"[ \t]+", " ", txt)
                txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
                self.cards.append({"hours": self._cur["hours"], "text": txt})
                self._in_card = False
                self._cur = None

    def handle_data(self, data):
        if not self._in_card:
            return
        if self._in_hours:
            m = re.search(r"([\d,\.]+)\s*(?:hrs|小时)", data, re.I)
            if m:
                try:
                    self._cur["hours"] = float(m.group(1).replace(",", ""))
                except ValueError:
                    pass
        elif self._in_text and self._skip_depth == 0:
            self._cur["text_parts"].append(data)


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


def is_valid_review(txt, min_len=15):
    t = txt.strip()
    if len(t) < min_len:
        return False
    for pat in PLACEHOLDER_PATTERNS:
        if re.match(pat, t, re.I):
            return False
    return True


def fetch_side(appid, side, target_count, languages=("schinese", "english"), max_chars=900):
    """抓取单侧（positive / negative）高价值评论，简中优先、英文回退。"""
    if target_count <= 0:
        return []
    endpoint = "positivereviews" if side == "positive" else "negativereviews"
    collected = []
    seen_texts = set()

    for lang in languages:
        if len(collected) >= target_count:
            break
        url = (
            f"https://steamcommunity.com/app/{appid}/{endpoint}/"
            f"?p=1&browsefilter=toprated&filterLanguage={lang}"
        )
        try:
            html_text = http_get(url)
        except Exception:
            continue
        parser = ReviewCardParser()
        parser.feed(html_text)
        for c in parser.cards:
            t = c["text"]
            if not is_valid_review(t):
                continue
            key = t[:80]
            if key in seen_texts:
                continue
            seen_texts.add(key)
            collected.append({
                "voted_up": side == "positive",
                "lang": lang,
                "hours": c["hours"],
                "text": t[:max_chars],
            })
            if len(collected) >= target_count:
                break
    return collected


def fetch_game_reviews(game, rev_dir, pos_quota=10, neg_quota=8, refresh=False):
    aid = str(game["appid"])
    out_file = os.path.join(rev_dir, f"{aid}.json")
    if not refresh and os.path.exists(out_file):
        try:
            with open(out_file, encoding="utf-8") as f:
                cached = json.load(f)
            if cached.get("pos_count", 0) > 0 or cached.get("neg_count", 0) > 0:
                return cached
        except Exception:
            pass

    pos = fetch_side(aid, "positive", pos_quota)
    neg = fetch_side(aid, "negative", neg_quota)
    hrs = [r["hours"] for r in (pos + neg) if r["hours"] is not None]
    med_h = round(statistics.median(hrs), 1) if hrs else None

    data = {
        "appid": aid,
        "name": game.get("name") or game.get("orig_name") or "",
        "fetched_at": time.strftime("%Y-%m-%d"),
        "pos_count": len(pos),
        "neg_count": len(neg),
        "pos_schinese": sum(1 for r in pos if r["lang"] == "schinese"),
        "pos_english": sum(1 for r in pos if r["lang"] == "english"),
        "neg_schinese": sum(1 for r in neg if r["lang"] == "schinese"),
        "neg_english": sum(1 for r in neg if r["lang"] == "english"),
        "sample_median_hours": med_h,
        "positive": pos,
        "negative": neg,
    }
    os.makedirs(rev_dir, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data


def load_games(master_path):
    with open(master_path, encoding="utf-8") as f:
        raw = json.load(f)
    if isinstance(raw, list):
        return raw
    if isinstance(raw, dict):
        return raw.get("games") or raw.get("rows") or []
    return []


def normalize_game(g):
    aid = g.get("appid")
    if not aid:
        for k in ("url", "shop", "steam_url"):
            m = re.search(r"/app/(\d+)", str(g.get(k) or ""))
            if m:
                aid = m.group(1)
                break
    if not aid:
        return None
    out = dict(g)
    out["appid"] = str(aid)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    default_data = os.path.join(os.path.dirname(here), "data")

    ap = argparse.ArgumentParser(description="Steam 分层评论采样器（10 好评 + 8 差评，v3.3）")
    ap.add_argument(
        "--master",
        default=os.path.join(default_data, "master_v3.json"),
        help="主数据 JSON 路径（v3_steam_master.py 产物或兼容 rows 结构）",
    )
    ap.add_argument(
        "--out-dir",
        default=os.path.join(default_data, "reviews"),
        help="评论输出目录（每款一个 <appid>.json）",
    )
    ap.add_argument("--pos", type=int, default=10, help="好评目标样本数（默认 10）")
    ap.add_argument("--neg", type=int, default=8, help="差评目标样本数（默认 8）")
    ap.add_argument(
        "--min-pct",
        type=float,
        default=80.0,
        help="只抓取全语言好评率 ≥ 此阈值的正式游戏（默认 80.0；设为 0 抓取全部）",
    )
    ap.add_argument("--workers", type=int, default=4, help="并发线程数（默认 4）")
    ap.add_argument("--appid", default="", help="仅抓取指定 AppID（逗号分隔，调试用）")
    ap.add_argument("--refresh", action="store_true", help="忽略本地缓存强制重抓")
    args = ap.parse_args()

    rev_dir = os.path.abspath(args.out_dir)
    os.makedirs(rev_dir, exist_ok=True)

    raw_games = [normalize_game(g) for g in load_games(args.master)]
    raw_games = [g for g in raw_games if g is not None]

    if args.appid.strip():
        wanted = {x.strip() for x in args.appid.split(",") if x.strip()}
        targets = [g for g in raw_games if g["appid"] in wanted]
    else:
        targets = []
        for g in raw_games:
            if "fetch_ok" in g and not g.get("fetch_ok"):
                continue
            if g.get("type") and g.get("type") != "game":
                continue
            name = g.get("name") or g.get("orig_name") or ""
            if re.search(r"\b(demo|prologue|playtest)\b", name, re.I):
                continue
            pct = g.get("all_pct")
            if args.min_pct > 0 and pct is not None and pct < args.min_pct:
                continue
            if args.min_pct > 0 and pct is None and "all_pct" in g:
                continue
            targets.append(g)

    print(
        f"Fetching stratified reviews ({args.pos} pos + {args.neg} neg) "
        f"for {len(targets)} games -> {rev_dir}",
        flush=True,
    )
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [
            ex.submit(fetch_game_reviews, g, rev_dir, args.pos, args.neg, args.refresh)
            for g in targets
        ]
        for fut in concurrent.futures.as_completed(futs):
            fut.result()
            done += 1
            if done % 10 == 0 or done == len(targets):
                print(f"Reviews progress: {done}/{len(targets)}", flush=True)


if __name__ == "__main__":
    main()
