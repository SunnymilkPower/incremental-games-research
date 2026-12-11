"""Write reader-first 3-zone 29-column 主表 to 金山文档 with Steam tier coloring,
free-game price highlight, AI/limited highlights, header styling, and wrapText on C/J.
"""
import json
import os
import sys
import time

sys.path.insert(0, r"F:\寻物游戏更新\_tmp")
import wps

URL = "https://www.kdocs.cn/l/cgvIBcSOV4za"
DATA = r"f:\反重力游戏文章修改\workflow-v2\data"
MAIN_JSON = os.path.join(DATA, "main_table_v3.json")


class Updater:
    def __init__(self, url):
        self.url = url
        self.c = wps.C()
        wps.ensure_session(self.c)

    def call(self, tool, args):
        r = self.c.call("tools/call", {"name": tool, "arguments": args})
        if "error" in r:
            raise RuntimeError(f"MCP error {tool}: {r['error']}")
        j = json.loads(r["result"]["content"][0]["text"])
        if j.get("code") not in (0, None) and j.get("result") != "ok":
            raise RuntimeError(f"WPS API error {tool}: {j}")
        return j

    def sheets_map(self):
        info = self.call("sheet.get_sheets_info", {"url": self.url})
        return {s["sheetName"]: s for s in info["data"]["detail"]["sheetsInfo"]}


def esc_formula(s):
    return str(s).replace('"', '""')


def score_xf(pct):
    """Steam official review tier colors."""
    if pct is None:
        return None
    if pct >= 95.0:   # 好评如潮 - Steam 亮蓝
        return {"fontColor": "#0066CC", "bgColor": "#E6F4FF", "bold": True}
    if pct >= 90.0:   # 特别好评(高) - 深青绿
        return {"fontColor": "#0F766E", "bgColor": "#E6FAF5", "bold": True}
    if pct >= 80.0:   # 特别好评 - 森林绿
        return {"fontColor": "#1E7E34", "bgColor": "#EDF7ED"}
    if pct >= 70.0:   # 多半好评 - 暖黄
        return {"fontColor": "#856404", "bgColor": "#FFF9E6"}
    if pct >= 40.0:   # 褒贬不一 - 暖橙
        return {"fontColor": "#C2410C", "bgColor": "#FFF0E5"}
    return {"fontColor": "#C00000", "bgColor": "#FDE8E8", "bold": True}  # 差评 - 红


def main():
    pkg = json.load(open(MAIN_JSON, encoding="utf-8"))
    headers = pkg["headers"]
    records = pkg["records"]
    nrows = 1 + len(records)
    ncols = len(headers)

    assert ncols == 29
    appids = [r["appid"] for r in records if r["appid"]]
    assert len(appids) == len(set(appids)), "Duplicate AppIDs!"

    u = Updater(URL)
    smap = u.sheets_map()
    sid_main = smap["主表"]["sheetId"]
    sid_log = smap["主表更新记录"]["sheetId"]

    # 1. Remove filter & clear entire range cleanly
    print(f"[1/6] Clearing 主表 (sheetId={sid_main})...", flush=True)
    try:
        u.call("sheet.delete_filters", {"url": URL, "worksheet_id": sid_main})
    except Exception:
        pass
    u.call("sheet.clear_range", {
        "url": URL, "worksheet_id": sid_main,
        "range": "A1:AD900",
        "clear_contents": True, "clear_formats": True, "clear_comments": True,
    })

    # 2. Write all cell values + =HYPERLINK() formulas on col 0
    ops = []
    for c_idx, h in enumerate(headers):
        ops.append({"opType": "formula", "rowFrom": 0, "rowTo": 0, "colFrom": c_idx, "colTo": c_idx, "formula": h})

    for r_idx, rec in enumerate(records, 1):
        row = rec["row"]
        href = rec.get("steam_url") or ""
        for c_idx, val in enumerate(row):
            if c_idx == 0 and href.startswith("http"):
                ops.append({
                    "opType": "formula", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 0, "colTo": 0,
                    "formula": f'=HYPERLINK("{esc_formula(href)}","{esc_formula(val)}")',
                })
            elif val != "" and val is not None:
                ops.append({
                    "opType": "formula", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": c_idx, "colTo": c_idx,
                    "formula": str(val),
                })

    print(f"[2/6] Writing {len(ops)} cells in batches of 95...", flush=True)
    total_b = (len(ops) + 94) // 95
    for bi, start in enumerate(range(0, len(ops), 95), 1):
        u.call("sheet.update_range_data", {"url": URL, "worksheet_id": sid_main, "rangeData": ops[start : start + 95]})
        if bi % 40 == 0 or bi == total_b:
            print(f"  data batch {bi}/{total_b}", flush=True)
        time.sleep(0.06)

    # 3. Apply clean styling & Steam tier coloring!
    fmt_ops = []
    # Header row: bold + soft slate fill
    fmt_ops.append({
        "opType": "format", "rowFrom": 0, "rowTo": 0, "colFrom": 0, "colTo": ncols - 1,
        "xf": {"bold": True, "fontColor": "#111827", "bgColor": "#E5EDF5", "fontSize": 10},
    })
    # Wrap text on C (玩法与好评亮点) and J (差评理由/避坑)
    fmt_ops.append({
        "opType": "format", "rowFrom": 1, "rowTo": nrows - 1, "colFrom": 2, "colTo": 2,
        "xf": {"wrapText": True},
    })
    fmt_ops.append({
        "opType": "format", "rowFrom": 1, "rowTo": nrows - 1, "colFrom": 9, "colTo": 9,
        "xf": {"wrapText": True},
    })

    for r_idx, rec in enumerate(records, 1):
        row = rec["row"]
        # Free game highlight on D (原价) & E (价格档位)
        if rec.get("is_free") or row[3] == "免费" or row[4] == "免费":
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 3, "colTo": 4,
                "xf": {"fontColor": "#155724", "bgColor": "#D4EDDA", "bold": True},
            })
        # Steam rating color on F (好评率) & G (口碑档位)
        s_xf = score_xf(rec.get("all_pct"))
        if s_xf:
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 5, "colTo": 6,
                "xf": s_xf,
            })
        # SC divergence alert on K (简中口碑分化)
        if "⚠️" in row[10]:
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 10, "colTo": 10,
                "xf": {"fontColor": "#B45309", "bgColor": "#FEF3C7", "bold": True},
            })
        # AI disclosure colors on S (col 18)
        if row[18] == "是":
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 18, "colTo": 18,
                "xf": {"fontColor": "#C00000", "bold": True},
            })
        elif row[18] == "疑似":
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 18, "colTo": 18,
                "xf": {"fontColor": "#B45309", "bold": True},
            })
        # Profile limited alert on T (col 19)
        if row[19] == "受限":
            fmt_ops.append({
                "opType": "format", "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 19, "colTo": 19,
                "xf": {"fontColor": "#C00000"},
            })

    print(f"[3/6] Applying {len(fmt_ops)} format ops (Steam rating tiers / free green / AI / wrapText)...", flush=True)
    fb_tot = (len(fmt_ops) + 94) // 95
    for bi, start in enumerate(range(0, len(fmt_ops), 95), 1):
        u.call("sheet.update_range_data", {"url": URL, "worksheet_id": sid_main, "rangeData": fmt_ops[start : start + 95]})
        if bi % 10 == 0 or bi == fb_tot:
            print(f"  format batch {bi}/{fb_tot}", flush=True)
        time.sleep(0.06)

    # 4. Set reader-first column widths & open filter
    print("[4/6] Setting column widths & enabling auto-filter...", flush=True)
    WIDTHS_29 = [
        185,  # A: 游戏名
        125,  # B: 游戏类型
        260,  # C: 玩法与好评亮点
        65,   # D: 原价
        85,   # E: 价格档位
        75,   # F: 好评率
        130,  # G: 口碑档位
        115,  # H: 评测体量档
        80,   # I: 中文支持
        240,  # J: 差评理由/避坑
        110,  # K: 简中口碑分化
        105,  # L: 时长档位
        90,   # M: 评论区时长
        70,   # N: 挂机放置
        60,   # O: 增量
        75,   # P: 桌面伴侣
        105,  # Q: 发售状态
        115,  # R: DLC/内购
        90,   # S: 使用AI辅助
        95,   # T: 个人资料受限
        175,  # U: 额外注意事项
        75,   # V: 历史最低
        75,   # W: 现价
        95,   # X: 全语言评测数
        105,  # Y: SteamDB综合分
        100,  # Z: 上线日期
        125,  # AA: 开发商
        125,  # AB: 发行商
        85,   # AC: AppID
    ]
    for ci, px in enumerate(WIDTHS_29):
        u.call("sheet.set_range_width_height", {
            "url": URL, "worksheet_id": sid_main,
            "range": {"row_from": 0, "row_to": 0, "col_from": ci, "col_to": ci},
            "width": int(px * 15),
        })

    u.call("sheet.open_filters", {
        "url": URL, "worksheet_id": sid_main,
        "expand_filter_range": False,
        "range": {"rowFrom": 0, "rowTo": nrows - 1, "colFrom": 0, "colTo": ncols - 1},
    })

    # 5. Append update log
    print("[5/6] Updating 主表更新记录...", flush=True)
    log_row = smap["主表更新记录"]["rowTo"] + 1
    log_msg = (
        "v3.3 读者首屏列序重排与配色升级：按「游戏名→类型→玩法亮点→原价/价格档→好评率/Steam6档口碑→体量→中文」"
        "重排首屏 A–I 列，厂商列移至最末尾 AA/AB；按 Steam 官方 6 档好评规则给好评列上色，免费游戏价格栏绿底标注，"
        "AI 辅助红/黄标色，C/J 列开启自动换行。"
    )
    u.call("sheet.update_range_data", {
        "url": URL, "worksheet_id": sid_log,
        "rangeData": [
            {"opType": "formula", "rowFrom": log_row, "rowTo": log_row, "colFrom": 0, "colTo": 0, "formula": "2026-12-11"},
            {"opType": "formula", "rowFrom": log_row, "rowTo": log_row, "colFrom": 1, "colTo": 1, "formula": log_msg},
        ]
    })

    # 6. Verify readback
    print("[6/6] Verifying readback...", flush=True)
    rb = u.call("sheet.get_range_data", {
        "url": URL, "worksheet_id": sid_main,
        "range": {"rowFrom": 0, "rowTo": 2, "colFrom": 0, "colTo": 9}
    })
    cells = {(c["rowFrom"], c["colFrom"]): c.get("cellText", "") for c in rb["data"]["detail"].get("rangeData", [])}
    print("Headers A..J:", [cells.get((0, i)) for i in range(10)])
    print("Row 1 A..I:", [cells.get((1, i)) for i in range(9)])
    print("DONE!")


if __name__ == "__main__":
    main()
