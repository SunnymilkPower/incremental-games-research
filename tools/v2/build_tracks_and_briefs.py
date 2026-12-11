"""Single-source-of-truth exporter:
Reads master.json + tracks_config.json + reviews/<appid>.json and generates:
1. data/catalog_all.csv & data/catalog_all.md (all 110 games verified)
2. data/tracks_summary.md (5 clean tracks + 4 ready-to-write 小黑盒 article plans)
3. briefs/<appid>.md (standardized gameplay-first raw material packs for all top article picks)
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASTER_PATH = os.path.join(ROOT, "data", "master.json")
TRACKS_PATH = os.path.join(ROOT, "data", "tracks_config.json")
REV_DIR = os.path.join(ROOT, "data", "reviews")
BRIEFS_DIR = os.path.join(ROOT, "briefs")


def fmt_price(g):
    if g.get("is_free"):
        return "免费"
    pi = g.get("price_initial_cny")
    if pi is None:
        return "未知"
    return f"¥{int(pi)}" if pi == int(pi) else f"¥{pi:.2f}"


def fmt_info_bar(g, track_label):
    parts = [f"原价 {fmt_price(g)}" if not g.get("is_free") else "免费开玩"]
    all_pct = g.get("all_pct")
    all_tot = g.get("all_total") or 0
    if all_pct is not None:
        sc_note = ""
        if g.get("sc_pct") is not None and g.get("sc_vs_all_gap") is not None and g["sc_vs_all_gap"] <= -10.0:
            sc_note = f"，简中 {g['sc_pct']:.0f}%"
        low_note = "，样本较小" if all_tot < 100 else ""
        parts.append(f"全语言 {all_pct:.0f}%（{all_tot:,} 评{sc_note}{low_note}）")
    parts.append("支持简中" if g.get("has_schinese") else "无简体中文")
    if g.get("is_early_access"):
        parts.append("抢先体验")
    parts.append(track_label)
    if g.get("has_ai_disclosure"):
        parts.append("商店页标注含 AI 辅助内容")
    if g.get("profile_limited"):
        parts.append("个人资料功能受限")
    return "｜".join(parts)


def suggest_tier(g, track_key):
    if track_key == "desktop_idle" or (g.get("all_total") or 0) < 60:
        return "B 档（100–170 字）"
    if track_key == "long_incremental":
        return "S 档（280–400 字）"
    return "A 档（180–280 字）"


def write_brief(g, track_key, track_short):
    aid = g["appid"]
    rf = os.path.join(REV_DIR, f"{aid}.json")
    rv = json.load(open(rf, encoding="utf-8")) if os.path.exists(rf) else None

    tier = suggest_tier(g, track_key)
    info_bar = fmt_info_bar(g, track_short)

    lines = [
        f"# 原始资料包：{g['name']}（AppID {aid}）",
        "",
        "## 一、建议定调卡骨架（写作前先确认此表）",
        f"- 游戏名：{g['name']}（AppID {aid}）",
        f"- 建议档位：{tier}",
        f"- 所属赛道：{track_short}",
        f"- 底部信息条：`{info_bar}`",
        "",
        "## 二、商店原始简介（玩法优先放在最前）",
        f"- Steam 商店一句话简介：{g.get('short_description') or '无'}",
        f"- 用户标签：{' / '.join(g.get('tags') or [])}",
        "",
        "### 商店详情正文（已清洗 HTML）",
        g.get("about_text") or "无",
        "",
    ]

    if rv:
        lines.append(f"## 三、分层高赞好评原文（共 {rv['pos_count']} 条，样本中位时长 {rv['sample_median_hours']} 小时）")
        lines.append("")
        if not rv["positive"]:
            lines.append("- 未抓取到有效好评原文")
        for i, r in enumerate(rv["positive"], 1):
            hr = f"{r['hours']}h" if r["hours"] is not None else "时长未知"
            txt = r["text"].replace("\n", " ")
            lines.append(f"{i}. [{r['lang']} | {hr}] {txt}")
        lines.append("")

        lines.append(f"## 四、分层高赞差评原文（共 {rv['neg_count']} 条）")
        lines.append("")
        if not rv["negative"]:
            if (g.get("all_down") or 0) < 10:
                lines.append(f"- 全站差评极少（总计仅 {g.get('all_down', 0)} 条差评），无须硬凑差评。")
            else:
                lines.append("- 未抓取到有效差评原文")
        for i, r in enumerate(rv["negative"], 1):
            hr = f"{r['hours']}h" if r["hours"] is not None else "时长未知"
            txt = r["text"].replace("\n", " ")
            lines.append(f"{i}. [{r['lang']} | {hr}] {txt}")
        lines.append("")
    else:
        lines.append("## 三、评论原文\n\n- 尚未抓取评论样本\n")

    lines.extend([
        "## 五、底部结构化元数据（供核对，不直接塞进正文）",
        f"- Steam 链接：{g['url']}",
        f"- 发售日期：{g.get('release_date')}（抢先体验：{'是' if g.get('is_early_access') else '否'}）",
        f"- 开发商：{', '.join(g.get('developers') or [])}",
        f"- 国区原价：{fmt_price(g)}（当前折扣：{g.get('discount_percent', 0)}%）",
        f"- 全语言口碑：{g.get('all_pct')}%（共 {g.get('all_total', 0):,} 评；SteamDB Rating {g.get('steamdb_rating')}）",
        f"- 简中口碑：{str(g.get('sc_pct')) + '%' if g.get('sc_pct') is not None else '未单列'}（{g.get('sc_total') or '-'} 评）",
        f"- 简体中文：{'支持' if g.get('has_schinese') else '不支持'}｜DLC 数：{g.get('dlc_count', 0)}｜个人资料受限：{'是' if g.get('profile_limited') else '否'}",
        f"- AI 生成披露：{'是 — ' + (g.get('ai_disclosure_text') or '') if g.get('has_ai_disclosure') else '无'}",
        "",
    ])

    os.makedirs(BRIEFS_DIR, exist_ok=True)
    with open(os.path.join(BRIEFS_DIR, f"{aid}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    master = json.load(open(MASTER_PATH, encoding="utf-8"))["games"]
    by_id = {g["appid"]: g for g in master}
    cfg = json.load(open(TRACKS_PATH, encoding="utf-8"))

    # Reverse map appid -> track
    id_to_track = {}
    for tk, info in cfg["tracks"].items():
        for aid in info["appids"]:
            id_to_track[aid] = tk

    # 1. Export catalog_all.csv
    csv_path = os.path.join(ROOT, "data", "catalog_all.csv")
    fields = [
        "appid", "name", "track", "source", "type", "release_year", "is_free",
        "price_initial_cny", "has_schinese", "all_total", "all_pct", "steamdb_rating",
        "sc_total", "sc_pct", "sc_vs_all_gap", "is_early_access", "has_ai_disclosure",
        "profile_limited", "dlc_count", "url"
    ]
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for g in master:
            row = {k: g.get(k) for k in fields}
            row["track"] = id_to_track.get(g["appid"], "below80_archive")
            w.writerow(row)

    # 2. Export tracks_summary.md
    short_labels = {
        "long_incremental": "长线多层转生增量",
        "short_active": "短篇主动增量",
        "desktop_idle": "桌面常驻轻增量",
        "watchlist_low_sample": "高口碑冷门观察池",
        "excluded_misclassified": "建议移出/误判",
    }

    md = [
        "# 重构后增量游戏分赛道总览与小黑盒专题规划",
        "",
        "排序统一采用 **SteamDB Rating（贝叶斯平滑评分）**，彻底解决“11 篇 100% 霸榜”和“简中/全语言口径混排”两大历史缺陷。",
        "",
    ]

    for tk, info in cfg["tracks"].items():
        items = [by_id[aid] for aid in info["appids"] if aid in by_id]
        items.sort(key=lambda x: (-(x.get("steamdb_rating") or 0), -(x.get("all_total") or 0)))
        md.append(f"## {info['title']}（{len(items)} 款）")
        md.append("")
        md.append(info["desc"])
        md.append("")
        if tk == "excluded_misclassified":
            md.append("| AppID | 游戏名 | 全语言口碑 | 移出原因 |")
            md.append("|---|---|---|---|")
            for g in items:
                rsn = info["reasons"].get(g["appid"], "")
                md.append(f"| {g['appid']} | [{g['name']}]({g['url']}) | {g.get('all_pct')}%（{g.get('all_total',0):,} 评） | {rsn} |")
        else:
            md.append("| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |")
            md.append("|---|---|---|---|---|---|---|---|---|---|---|")
            for idx, g in enumerate(items, 1):
                aid = g["appid"]
                rf = os.path.join(REV_DIR, f"{aid}.json")
                if os.path.exists(rf):
                    rv = json.load(open(rf, encoding="utf-8"))
                    samp = f"{rv['pos_count']}/{rv['neg_count']}"
                else:
                    samp = "-"
                sc_s = f"{g['sc_pct']:.0f}%({g['sc_total']})" if g.get("sc_pct") is not None else "-"
                if g.get("sc_vs_all_gap") is not None and g["sc_vs_all_gap"] <= -10.0:
                    sc_s += " ⚠️"
                src_tag = "补齐" if g["source"].startswith("backfill") else ("救回" if g.get("orig_tier") == "below80" else "原库")
                cn = "✓" if g.get("has_schinese") else "✗"
                md.append(
                    f"| {idx} | {aid} | [{g['name']}]({g['url']}) | {g.get('steamdb_rating')} | "
                    f"{g.get('all_pct')}% ({g.get('all_total',0):,}) | {sc_s} | {fmt_price(g)} | {cn} | {g.get('release_year') or '-'} | {src_tag} | {samp} |"
                )
        md.append("")

    # Below 80 archive summary
    below = [g for g in master if g["appid"] not in id_to_track]
    md.append(f"## 全语言 80% 以下归档池（{len(below)} 款，不进入主推）")
    md.append("")
    md.append("| AppID | 游戏名 | 全语言口碑 | 简中口碑 | 原价 |")
    md.append("|---|---|---|---|---|")
    for g in below:
        sc_s = f"{g['sc_pct']:.0f}%" if g.get("sc_pct") is not None else "-"
        md.append(f"| {g['appid']} | [{g['name']}]({g['url']}) | {g.get('all_pct')}% ({g.get('all_total',0):,}) | {sc_s} | {fmt_price(g)} |")
    md.append("")

    # Suggested 4 articles
    md.append("## 小黑盒四篇强主题专题选题规划（每篇 10 款，总字数约 2,500–3,500 字）")
    md.append("")
    article_appids = set()
    for art in cfg["suggested_articles"]:
        md.append(f"### {art['title']}")
        md.append(f"- 目标受众：{art['target_audience']}")
        md.append("")
        md.append("| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |")
        md.append("|---|---|---|---|---|---|---|")
        for i, aid in enumerate(art["appids"], 1):
            g = by_id[aid]
            tk = id_to_track.get(aid, "short_active")
            article_appids.add(aid)
            tier = suggest_tier(g, tk)
            cn = "✓" if g.get("has_schinese") else "✗"
            md.append(
                f"| {i} | {g['name']} (`{aid}`) | {tier} | {g.get('all_pct')}% ({g.get('all_total',0):,}) | "
                f"{fmt_price(g)} | {cn} | [briefs/{aid}.md](../briefs/{aid}.md) |"
            )
        md.append("")

    with open(os.path.join(ROOT, "data", "tracks_summary.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # 3. Generate standardized briefs for ALL qualified non-excluded games!
    brief_cnt = 0
    for tk in ("long_incremental", "short_active", "desktop_idle", "watchlist_low_sample"):
        for aid in cfg["tracks"][tk]["appids"]:
            if aid in by_id:
                write_brief(by_id[aid], tk, short_labels[tk])
                brief_cnt += 1

    print(f"Exported catalog_all.csv, tracks_summary.md, and {brief_cnt} standardized briefs!")


if __name__ == "__main__":
    main()
