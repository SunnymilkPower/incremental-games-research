"""抓 Steam 商店页要点（国区、简中）。用于补齐 meta.md 的基础数据。

用法：python tools/fetch_steam.py <appid> [<appid> ...]
"""
import json
import re
import sys
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def fetch(appid):
    url = "https://store.steampowered.com/app/%s/?cc=cn&l=schinese" % appid
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    html = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    name = re.search(r'id="appHubAppName"[^>]*>([^<]+)<', html)
    devs = re.findall(r'id="developers_list"[^>]*>(.*?)</div>', html, re.S)
    date = re.search(r'<div class="release_date">.*?<div class="date">([^<]+)</div>', html, re.S)
    price = re.search(r'data-price-final="(\d+)"', html)
    score = re.search(r"此游戏的 [\d,]+ 篇用户评测中有 (\d+)% 为好评", html)
    tags = re.findall(r'class="app_tag"[^>]*>\s*([^<]+?)\s*</a>', html)
    about = re.search(r'id="game_area_description".*?>(.*?)</div>', html, re.S)
    block = re.sub(r"<[^>]+>", "\n", about.group(1)) if about else ""
    block = [l.strip() for l in block.splitlines() if l.strip()]
    return {
        "appid": appid,
        "name": name.group(1).strip() if name else "",
        "developers": [re.sub(r"<[^>]+>", "", d).strip() for d in devs],
        "release": date.group(1).strip() if date else "",
        "price_cents": int(price.group(1)) if price else None,
        "positive_pct": int(score.group(1)) if score else None,
        "tags": tags[:8],
        "about": block[:1200],
    }


def main():
    for appid in sys.argv[1:]:
        try:
            print(json.dumps(fetch(appid), ensure_ascii=False, indent=1))
        except Exception as e:
            print(json.dumps({"appid": appid, "error": str(e)[:120]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
