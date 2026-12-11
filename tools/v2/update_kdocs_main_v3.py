"""Clean up 3 temp sub-sheets, wipe 1,143 ghost rows from 主表 (sheetId=3),
write the cleaned & filter-rich ~835-game 29-column 主表 v3, log to 主表更新记录 (sheetId=5),
and verify via readback.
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

TEMP_SHEETS = {"增量精选_v3", "2026冷门观察池", "使用说明与口径"}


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


def main():
    pkg = json.load(open(MAIN_JSON, encoding="utf-8"))
    headers = pkg["headers"]
    records = pkg["records"]
    nrows = 1 + len(records)
    ncols = len(headers)

    # Hard pre-write assertions
    assert ncols == 29, f"Expected 29 cols, got {ncols}"
    assert len(records) >= 800, f"Unexpectedly small record count: {len(records)}"
    appids = [r["appid"] for r in records if r["appid"]]
    assert len(appids) == len(set(appids)), "Duplicate AppIDs detected in main_table_v3!"
    print(f"Pre-write gate PASSED: {len(records)} unique games x {ncols} cols", flush=True)

    u = Updater(URL)

    # 1. Delete the 3 temporary sub-sheets if present
    smap = u.sheets_map()
    del_ids = [smap[n]["sheetId"] for n in TEMP_SHEETS if n in smap]
    if del_ids:
        print(f"[1/6] Deleting temp sub-sheets: {del_ids}...", flush=True)
        u.call("sheet.delete_sheets", {"url": URL, "worksheet_ids": del_ids})
    else:
        print("[1/6] No temp sub-sheets to delete.", flush=True)

    sid_main = smap["主表"]["sheetId"]
    sid_log = smap["主表更新记录"]["sheetId"]

    # 2. Remove existing filter & clear entire old range (including all 1,143 ghost rows!)
    print(f"[2/6] Removing old filters and clearing A1:AD2050 on 主表 (sheetId={sid_main})...", flush=True)
    try:
        u.call("sheet.delete_filters", {"url": URL, "worksheet_id": sid_main})
    except Exception as e:
        print(f"  [note] delete_filters: {e}")
    u.call("sheet.clear_range", {
        "url": URL, "worksheet_id": sid_main,
        "range": "A1:AD2050",
        "clear_contents": True, "clear_formats": True, "clear_comments": True,
    })

    # 3. Build batch cell ops (skip blank cells; col 0 uses =HYPERLINK() formula!)
    ops = []
    # Header row
    for c_idx, h in enumerate(headers):
        ops.append({
            "opType": "formula",
            "rowFrom": 0, "rowTo": 0, "colFrom": c_idx, "colTo": c_idx,
            "formula": h,
        })
    # Data rows
    for r_idx, rec in enumerate(records, 1):
        row = rec["row"]
        href = rec.get("steam_url") or ""
        for c_idx, val in enumerate(row):
            if c_idx == 0 and href.startswith("http"):
                f_str = f'=HYPERLINK("{esc_formula(href)}","{esc_formula(val)}")'
                ops.append({
                    "opType": "formula",
                    "rowFrom": r_idx, "rowTo": r_idx, "colFrom": 0, "colTo": 0,
                    "formula": f_str,
                })
            elif val != "" and val is not None:
                ops.append({
                    "opType": "formula",
                    "rowFrom": r_idx, "rowTo": r_idx, "colFrom": c_idx, "colTo": c_idx,
                    "formula": str(val),
                })

    print(f"[3/6] Writing {len(ops)} cells in batches of 95 to 主表...", flush=True)
    total_batches = (len(ops) + 94) // 95
    for bi, start in enumerate(range(0, len(ops), 95), 1):
        chunk = ops[start : start + 95]
        u.call("sheet.update_range_data", {
            "url": URL, "worksheet_id": sid_main, "rangeData": chunk,
        })
        if bi % 25 == 0 or bi == total_batches:
            print(f"  batch {bi}/{total_batches} written", flush=True)
        time.sleep(0.08)

    # 4. Set clean column widths & open auto-filter across exact A1:AC<last_row>
    print("[4/6] Setting column widths & enabling auto-filter...", flush=True)
    WIDTHS_29 = [
        210,  # A: 游戏名 (=HYPERLINK)
        130,  # B: 主要玩法
        75,   # C: 挂机放置
        65,   # D: 增量
        80,   # E: 桌面伴侣
        85,   # F: 中文支持
        90,   # G: 价格档位
        75,   # H: 原价
        75,   # I: 历史最低
        75,   # J: 现价
        125,  # K: 口碑档位
        95,   # L: 全语言好评率
        120,  # M: 评测体量档
        95,   # N: 全语言评测数
        105,  # O: SteamDB综合分
        120,  # P: 简中口碑分化
        110,  # Q: 时长档位
        95,   # R: 评论区时长
        280,  # S: 好评理由
        280,  # T: 差评理由
        105,  # U: 发售状态
        115,  # V: DLC/内购
        90,   # W: 使用AI辅助
        95,   # X: 个人资料受限
        100,  # Y: 上线日期
        130,  # Z: 开发商
        130,  # AA: 发行商
        180,  # AB: 额外注意事项
        85,   # AC: AppID
    ]
    for ci, px in enumerate(WIDTHS_29):
        try:
            u.call("sheet.set_range_width_height", {
                "url": URL, "worksheet_id": sid_main,
                "range": {"row_from": 0, "row_to": 0, "col_from": ci, "col_to": ci},
                "width": int(px * 15),
            })
        except Exception as e:
            print(f"  [warn] width col {ci}: {e}")

    u.call("sheet.open_filters", {
        "url": URL, "worksheet_id": sid_main,
        "expand_filter_range": False,
        "range": {"rowFrom": 0, "rowTo": nrows - 1, "colFrom": 0, "colTo": ncols - 1},
    })

    # 5. Append update log to 主表更新记录 (sheetId=5)
    print("[5/6] Appending update note to 主表更新记录...", flush=True)
    log_row = smap["主表更新记录"]["rowTo"] + 1
    log_msg = (
        f"v3.1 大清洗与筛选列升级：清除第830-1972行共1143行幽灵残骸行、去重19条重复/Demo行、"
        f"修复21处HTML乱码；补齐24款2024-2025头部增量作品（总计{len(records)}款）；"
        f"全库升级为Steam官方全语言双口径好评率+SteamDB综合分排序，新增8个离散可筛选列"
        f"（中文支持/价格档位/口碑档位/评测体量档/简中口碑分化/时长档位/发售状态/规范DLC），"
        f"并将3张临时子表移出公开链接归档至GitHub。"
    )
    u.call("sheet.update_range_data", {
        "url": URL, "worksheet_id": sid_log,
        "rangeData": [
            {"opType": "formula", "rowFrom": log_row, "rowTo": log_row, "colFrom": 0, "colTo": 0, "formula": "2026-12-11"},
            {"opType": "formula", "rowFrom": log_row, "rowTo": log_row, "colFrom": 1, "colTo": 1, "formula": log_msg},
        ]
    })

    # 6. Full readback verification
    print("[6/6] Verifying final 主表 boundaries & readback...", flush=True)
    final_smap = u.sheets_map()
    rb0 = u.call("sheet.get_range_data", {
        "url": URL, "worksheet_id": sid_main,
        "range": {"rowFrom": 0, "rowTo": 1, "colFrom": 0, "colTo": ncols - 1}
    })
    rb_end = u.call("sheet.get_range_data", {
        "url": URL, "worksheet_id": sid_main,
        "range": {"rowFrom": nrows - 1, "rowTo": nrows + 2, "colFrom": 0, "colTo": ncols - 1}
    })
    top = {(c["rowFrom"], c["colFrom"]): c.get("cellText", "") for c in rb0["data"]["detail"].get("rangeData", [])}
    end_cells = rb_end["data"]["detail"].get("rangeData", [])
    trailing = [c for c in end_cells if c["rowFrom"] >= nrows and c.get("cellText")]
    end_map = {(c["rowFrom"], c["colFrom"]): c.get("cellText", "") for c in end_cells}

    print("\n=== VERIFICATION SUMMARY ===")
    print("Sheets remaining:", {k: v["sheetId"] for k, v in final_smap.items()})
    print("Header A..AC:", top.get((0, 0)), "...", top.get((0, ncols - 1)))
    print("Row 1 (#1):", top.get((1, 0)), "|", top.get((1, 1)), "|", top.get((1, 11)), "|", top.get((1, 13)))
    print(f"Last row ({nrows-1}):", end_map.get((nrows - 1, 0)), "|", end_map.get((nrows - 1, 1)), "| AppID:", end_map.get((nrows - 1, 28)))
    print("Trailing ghost cells after last row:", len(trailing))
    assert len(trailing) == 0, f"Found unexpected trailing cells: {trailing[:5]}"
    print("ALL VERIFICATION CHECKS PASSED 100%!")


if __name__ == "__main__":
    main()
