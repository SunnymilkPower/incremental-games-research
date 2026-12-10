"""从 games/*/ 与 data/games.json 生成 index.md（分档目录）。

用法：python tools/build_index.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "games.json")
GAMES = os.path.join(ROOT, "games")


def load_rows():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)["games"]


def has_files(appid):
    d = os.path.join(GAMES, appid)
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if f.endswith(".md"))


def main():
    rows = load_rows()
    tiers = [("90-100", "90–100%"), ("80-90", "80–90%"), ("below80", "80% 以下（仅归档）")]
    out = ["# 目录", "", "按 Steam 好评率分档；链接指向每款游戏的资料目录。", ""]
    for key, title in tiers:
        sel = [r for r in rows if r.get("tier") == key]
        if not sel:
            continue
        out.append("## %s（%d 款）" % (title, len(sel)))
        out.append("")
        out.append("| 游戏 | 好评率 | 现价 | 资料 |")
        out.append("|---|---|---|---|")
        for r in sorted(sel, key=lambda x: -x["score"]):
            files = has_files(r["appid"])
            mark = " · ".join(f[:-3] for f in files) if files else "—"
            link = "[%s](games/%s/)" % (r["name"].replace("|", "\\|"), r["appid"])
            price = "免费" if r.get("free") else (r.get("now") or "—")
            out.append("| %s | %.0f%% | %s | %s |" % (link, r["score"], price, mark))
        out.append("")
    with open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    # 统计缺失
    miss = [r["appid"] for r in rows if r.get("tier") in ("80-90", "90-100") and not has_files(r["appid"])]
    print("写入 INDEX.md；缺少资料的入选游戏：%d" % len(miss))
    if miss:
        print(" ", ", ".join(miss))


if __name__ == "__main__":
    main()
