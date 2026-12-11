"""Hard quality-gate validator for master.json and stratified reviews."""
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASTER_PATH = os.path.join(ROOT, "data", "master.json")
REV_DIR = os.path.join(ROOT, "data", "reviews")
REPORT_JSON = os.path.join(ROOT, "data", "validation_report.json")
REPORT_MD = os.path.join(ROOT, "data", "validation_report.md")


def main():
    master = json.load(open(MASTER_PATH, encoding="utf-8"))["games"]

    issues = {
        "duplicate_appids": [],
        "url_appid_mismatches": [],
        "non_game_or_demo": [],
        "fetch_failed": [],
        "missing_required_fields": [],
        "sc_divergence_games": [],
        "rescued_from_below80": [],
        "low_sample_games": [],
        "review_sample_warnings": [],
    }

    c = Counter(g["appid"] for g in master)
    issues["duplicate_appids"] = [k for k, v in c.items() if v > 1]

    for g in master:
        aid = g["appid"]
        name = g.get("name") or g.get("orig_name") or ""
        m = re.search(r"/app/(\d+)/", g.get("url", ""))
        if not m or m.group(1) != aid:
            issues["url_appid_mismatches"].append(aid)

        if not g.get("fetch_ok"):
            issues["fetch_failed"].append({"appid": aid, "name": name, "errors": g.get("errors", [])})
            continue

        # Demo / Prologue / non-game gate
        if g.get("type") != "game" or re.search(r"\b(demo|prologue|playtest)\b", name, re.I):
            issues["non_game_or_demo"].append({"appid": aid, "name": name, "type": g.get("type")})

        # Required fields
        req_missing = []
        for k in ("name", "all_total", "all_pct", "release_date"):
            if g.get(k) is None or g.get(k) == "":
                req_missing.append(k)
        if not g.get("is_free") and g.get("price_initial_cny") is None:
            req_missing.append("price_initial_cny")
        if req_missing:
            issues["missing_required_fields"].append({"appid": aid, "name": name, "missing": req_missing})

        # SC vs All divergence
        gap = g.get("sc_vs_all_gap")
        if gap is not None and gap <= -10.0:
            issues["sc_divergence_games"].append({
                "appid": aid, "name": name,
                "all_pct": g["all_pct"], "all_total": g["all_total"],
                "sc_pct": g["sc_pct"], "sc_total": g["sc_total"],
                "gap": gap, "has_schinese": g["has_schinese"],
            })

        # Rescued from below80!
        if g.get("orig_tier") == "below80" and (g.get("all_pct") or 0) >= 80.0:
            issues["rescued_from_below80"].append({
                "appid": aid, "name": name,
                "orig_score": g.get("orig_score"),
                "all_pct": g["all_pct"], "all_total": g["all_total"],
                "sc_pct": g.get("sc_pct"),
            })

        # Low review sample (<100) among >=80%
        if (g.get("all_pct") or 0) >= 80.0 and (g.get("all_total") or 0) < 100 and g.get("type") == "game":
            issues["low_sample_games"].append({
                "appid": aid, "name": name, "all_pct": g["all_pct"], "all_total": g["all_total"],
            })

        # Review sample health
        rf = os.path.join(REV_DIR, f"{aid}.json")
        if os.path.exists(rf):
            rv = json.load(open(rf, encoding="utf-8"))
            if rv["pos_count"] == 0:
                issues["review_sample_warnings"].append({"appid": aid, "name": name, "reason": "0_positive"})
            elif rv["neg_count"] == 0 and (g.get("all_down") or 0) >= 30:
                issues["review_sample_warnings"].append({
                    "appid": aid, "name": name, "reason": f"0_negative_despite_{g['all_down']}_downs"
                })

    with open(REPORT_JSON, "w", encoding="utf-8") as f:
        json.dump(issues, f, ensure_ascii=False, indent=2)

    # Human-readable markdown report
    lines = [
        "# 数据硬门禁校验报告（validate_master.py）",
        "",
        f"- 候选总计：{len(master)} 款",
        f"- 主键重复数：{len(issues['duplicate_appids'])}（目标 = 0）",
        f"- URL/AppID 错配数：{len(issues['url_appid_mismatches'])}（目标 = 0）",
        f"- 抓取失败数：{len(issues['fetch_failed'])}",
        f"- 拦截非正式游戏 / Demo / Prologue：{len(issues['non_game_or_demo'])} 款",
        f"- 缺失必需字段：{len(issues['missing_required_fields'])} 款",
        f"- 从旧库 below80 救回的高分游戏（全语言 ≥80%）：{len(issues['rescued_from_below80'])} 款",
        f"- 简中口碑显著低于全语言（差值 ≤ -10%）：{len(issues['sc_divergence_games'])} 款",
        f"- 全语言 ≥80% 但评测不足 100 篇（移入冷门观察池）：{len(issues['low_sample_games'])} 款",
        f"- 评论样本异常告警：{len(issues['review_sample_warnings'])} 款",
        "",
    ]

    def add_section(title, items):
        lines.append(f"## {title}（{len(items)}）")
        lines.append("")
        if not items:
            lines.append("- 无")
        else:
            for it in items:
                lines.append(f"- `{it}`")
        lines.append("")

    add_section("拦截的 Demo / Prologue / 非游戏", issues["non_game_or_demo"])
    add_section("从旧库 below80 救回的高分作品", issues["rescued_from_below80"])
    add_section("简中口碑分化预警（简中低于全语言 ≥10%）", issues["sc_divergence_games"])
    add_section("评测不足 100 篇的高分新作（归入观察池）", issues["low_sample_games"])
    add_section("抓取失败或缺失字段", issues["fetch_failed"] + issues["missing_required_fields"])
    add_section("评论样本异常告警", issues["review_sample_warnings"])

    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Validation complete: dups={len(issues['duplicate_appids'])}, mismatches={len(issues['url_appid_mismatches'])}, "
          f"demos={len(issues['non_game_or_demo'])}, rescued={len(issues['rescued_from_below80'])}, "
          f"rev_warns={len(issues['review_sample_warnings'])}")


if __name__ == "__main__":
    main()
