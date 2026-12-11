"""Stratified Steam review fetcher (10 top positive + 8 top negative per game).

Uses proper HTMLParser on steamcommunity.com/app/<id>/positivereviews/ & negativereviews/
so nested Steam badges (Early Access, Received Free, Date Posted, Refunded) are cleanly
stripped instead of truncating the review body.

Language priority: Simplified Chinese first; supplements with English if below quota.
"""
import concurrent.futures
import json
import os
import re
import statistics
import time
import urllib.request
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASTER_PATH = os.path.join(ROOT, "data", "master.json")
REV_DIR = os.path.join(ROOT, "data", "reviews")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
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
    """Parse Steam Community review cards reliably, ignoring nested badge divs."""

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
            m = re.search(r"([\d,\.]+)\s*hrs", data)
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


def is_valid_review(txt):
    t = txt.strip()
    if len(t) < 15:
        return False
    for pat in PLACEHOLDER_PATTERNS:
        if re.match(pat, t, re.I):
            return False
    return True


def fetch_side(appid, side, target_count):
    """Fetch top-rated reviews for one polarity ('positive' or 'negative')."""
    endpoint = "positivereviews" if side == "positive" else "negativereviews"
    collected = []
    seen_texts = set()

    for lang in ("schinese", "english"):
        if len(collected) >= target_count:
            break
        url = (
            f"https://steamcommunity.com/app/{appid}/{endpoint}/"
            f"?p=1&browsefilter=toprated&filterLanguage={lang}"
        )
        try:
            html = http_get(url)
        except Exception:
            continue
        parser = ReviewCardParser()
        parser.feed(html)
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
                "text": t[:900],
            })
            if len(collected) >= target_count:
                break
    return collected


def fetch_game_reviews(game):
    aid = game["appid"]
    out_file = os.path.join(REV_DIR, f"{aid}.json")
    if os.path.exists(out_file):
        with open(out_file, encoding="utf-8") as f:
            cached = json.load(f)
            if cached.get("pos_count", 0) > 0 or cached.get("neg_count", 0) > 0:
                return cached

    pos = fetch_side(aid, "positive", 10)
    neg = fetch_side(aid, "negative", 8)
    hrs = [r["hours"] for r in (pos + neg) if r["hours"] is not None]
    med_h = round(statistics.median(hrs), 1) if hrs else None

    data = {
        "appid": aid,
        "name": game.get("name", game.get("orig_name")),
        "fetched_at": time.strftime("%Y-%m-%d"),
        "pos_count": len(pos),
        "neg_count": len(neg),
        "sample_median_hours": med_h,
        "positive": pos,
        "negative": neg,
    }
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data


def main():
    os.makedirs(REV_DIR, exist_ok=True)
    master = json.load(open(MASTER_PATH, encoding="utf-8"))["games"]
    # Fetch stratified reviews for all valid non-demo games with all_pct >= 80%
    targets = [
        g for g in master
        if g.get("fetch_ok")
        and g.get("type") == "game"
        and not re.search(r"\b(demo|prologue|playtest)\b", g.get("name", ""), re.I)
        and (g.get("all_pct") or 0) >= 80.0
    ]
    print(f"Fetching stratified reviews (10 pos + 8 neg) for {len(targets)} qualified games...", flush=True)
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(fetch_game_reviews, g) for g in targets]
        for fut in concurrent.futures.as_completed(futs):
            fut.result()
            done += 1
            if done % 10 == 0 or done == len(targets):
                print(f"Reviews progress: {done}/{len(targets)}", flush=True)


if __name__ == "__main__":
    main()
