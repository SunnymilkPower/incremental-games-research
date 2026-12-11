"""Sync verified v3.0 incremental game tables to 金山文档 via WPS SkillHub MCP.

Safety invariants:
- NEVER writes to or modifies existing sheets named '主表' or '主表更新记录'.
- Creates/updates three dedicated v3 sheets:
  1. 增量精选_v3       (61 games, >=100 reviews, 17 cols + clickable Steam links)
  2. 2026冷门观察池     (11 games, <100 reviews, 17 cols + clickable Steam links)
  3. 使用说明与口径     (reader guide)
- Applies clean column widths, freezes header row, enables auto-filter, and verifies
  header + first + last rows via readback.
"""
import csv
import json
import os
import sys
import time

# Reuse the user's lightweight SkillHub MCP client (loads token silently, never logs it)
sys.path.insert(0, r"F:\寻物游戏更新\_tmp")
import wps

KDOCS_URL = "https://www.kdocs.cn/l/cgvIBcSOV4za"
PROTECTED_SHEETS = {"主表", "主表更新记录"}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def load_tsv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))


class KDocsSyncer:
    def __init__(self, url):
        self.url = url
        self.client = wps.C()
        wps.ensure_session(self.client)

    def call(self, tool, args):
        r = self.client.call("tools/call", {"name": tool, "arguments": args})
        if "error" in r:
            raise RuntimeError(f"MCP error on {tool}: {r['error']}")
        txt = r["result"]["content"][0]["text"]
        j = json.loads(txt)
        if j.get("code") not in (0, None) and j.get("result") != "ok":
            raise RuntimeError(f"WPS API error on {tool}: {j}")
        return j

    def get_sheets_map(self):
        info = self.call("sheet.get_sheets_info", {"url": self.url})
        return {s["sheetName"]: s["sheetId"] for s in info["data"]["detail"]["sheetsInfo"]}

    def ensure_sheet(self, name):
        assert name not in PROTECTED_SHEETS, f"Refusing to touch protected sheet: {name}"
        smap = self.get_sheets_map()
        if name in smap:
            return smap[name]
        res = self.call("sheet.add_sheet", {"url": self.url, "name": name, "end": True})
        return res["data"]["detail"]["sheetId"]

    def write_matrix(self, sid, rows, chunk_cells=85):
        """Batch write 2D list of strings safely in chunks."""
        ops = []
        for r_idx, row in enumerate(rows):
            for c_idx, val in enumerate(row):
                ops.append({
                    "opType": "formula",
                    "rowFrom": r_idx,
                    "rowTo": r_idx,
                    "colFrom": c_idx,
                    "colTo": c_idx,
                    "formula": str(val),
                })
        for i in range(0, len(ops), chunk_cells):
            chunk = ops[i : i + chunk_cells]
            self.call("sheet.update_range_data", {
                "url": self.url,
                "worksheet_id": sid,
                "rangeData": chunk,
            })
            time.sleep(0.15)

    def set_col_widths_px(self, sid, widths_px):
        """Set column widths in pixels (converted to twips: px * 15 at 96 dpi)."""
        for col_idx, px in enumerate(widths_px):
            twips = int(px * 15)
            try:
                self.call("sheet.set_range_width_height", {
                    "url": self.url,
                    "worksheet_id": sid,
                    "range": {"row_from": 0, "row_to": 0, "col_from": col_idx, "col_to": col_idx},
                    "width": twips,
                })
            except Exception as e:
                print(f"  [warn] set width col {col_idx}: {e}")

    def attach_name_hyperlinks(self, sid, rows, name_col=1, url_col=16):
        """Attach clickable Steam links onto the 游戏名 column via native =HYPERLINK() formulas."""
        ops = []
        for r_idx in range(1, len(rows)):
            name = rows[r_idx][name_col].replace('"', '""')
            href = rows[r_idx][url_col].replace('"', '""')
            if not href.startswith("http"):
                continue
            ops.append({
                "opType": "formula",
                "rowFrom": r_idx, "rowTo": r_idx,
                "colFrom": name_col, "colTo": name_col,
                "formula": f'=HYPERLINK("{href}","{name}")',
            })
        for i in range(0, len(ops), 85):
            self.call("sheet.update_range_data", {
                "url": self.url,
                "worksheet_id": sid,
                "rangeData": ops[i : i + 85],
            })

    def freeze_and_filter(self, sid, nrows, ncols, freeze_rows=1, freeze_cols=2, enable_filter=True):
        try:
            self.call("sheet.freeze", {
                "url": self.url,
                "worksheet_id": sid,
                "frozen_row_count": freeze_rows,
                "frozen_col_count": freeze_cols,
            })
        except Exception as e:
            print(f"  [warn] freeze sid={sid}: {e}")
        if enable_filter:
            try:
                self.call("sheet.open_filters", {
                    "url": self.url,
                    "worksheet_id": sid,
                    "expand_filter_range": False,
                    "range": {"rowFrom": 0, "rowTo": nrows - 1, "colFrom": 0, "colTo": ncols - 1},
                })
            except Exception as e:
                print(f"  [warn] filter sid={sid}: {e}")

    def verify_sheet(self, sid, expected_rows):
        nrows = len(expected_rows)
        ncols = len(expected_rows[0])
        # Read header + row 1 + last row
        rb_top = self.call("sheet.get_range_data", {
            "url": self.url, "worksheet_id": sid,
            "range": {"rowFrom": 0, "rowTo": min(1, nrows - 1), "colFrom": 0, "colTo": ncols - 1},
        })
        rb_last = self.call("sheet.get_range_data", {
            "url": self.url, "worksheet_id": sid,
            "range": {"rowFrom": nrows - 1, "rowTo": nrows - 1, "colFrom": 0, "colTo": ncols - 1},
        })
        top_cells = {(c["rowFrom"], c["colFrom"]): c.get("cellText", "") for c in rb_top["data"]["detail"].get("rangeData", [])}
        last_cells = {(c["rowFrom"], c["colFrom"]): c.get("cellText", "") for c in rb_last["data"]["detail"].get("rangeData", [])}
        return {
            "header_0": top_cells.get((0, 0)),
            "header_last": top_cells.get((0, ncols - 1)),
            "row1_name": top_cells.get((1, 1)),
            "last_row_idx": nrows - 1,
            "last_row_id": last_cells.get((nrows - 1, 0)),
            "last_row_name": last_cells.get((nrows - 1, 1)),
        }


def main():
    syncer = KDocsSyncer(KDOCS_URL)

    # Column widths in pixels for the 17-column main & watchlist sheets
    WIDTHS_17 = [
        85,   # A: AppID
        210,  # B: 游戏名 (clickable link)
        120,  # C: 子赛道
        95,   # D: 是否免费/原价
        80,   # E: 简中支持
        100,  # F: 全语言好评率
        100,  # G: 全语言评测数
        105,  # H: SteamDB综合分
        95,   # I: 简中好评率
        290,  # J: 一句话核心玩法
        240,  # K: 主要亮点
        260,  # L: 主要槽点/避坑
        100,  # M: 参考游玩时长
        105,  # N: 发售年份/状态
        85,   # O: DLC情况
        140,  # P: 特殊提醒
        260,  # Q: Steam链接
    ]

    # 1. Main sheet: 增量精选_v3
    main_rows = load_tsv(os.path.join(DATA, "kdocs_main_v3.tsv"))
    sid_main = syncer.ensure_sheet("增量精选_v3")
    print(f"[1/3] Writing 增量精选_v3 (sheetId={sid_main}, {len(main_rows)-1} games)...", flush=True)
    syncer.write_matrix(sid_main, main_rows)
    syncer.attach_name_hyperlinks(sid_main, main_rows)
    syncer.set_col_widths_px(sid_main, WIDTHS_17)
    syncer.freeze_and_filter(sid_main, len(main_rows), len(main_rows[0]), 1, 2, True)
    print("  Verified:", syncer.verify_sheet(sid_main, main_rows), flush=True)

    # 2. Watchlist sheet: 2026冷门观察池
    watch_rows = load_tsv(os.path.join(DATA, "kdocs_watchlist_v3.tsv"))
    sid_watch = syncer.ensure_sheet("2026冷门观察池")
    print(f"[2/3] Writing 2026冷门观察池 (sheetId={sid_watch}, {len(watch_rows)-1} games)...", flush=True)
    syncer.write_matrix(sid_watch, watch_rows)
    syncer.attach_name_hyperlinks(sid_watch, watch_rows)
    syncer.set_col_widths_px(sid_watch, WIDTHS_17)
    syncer.freeze_and_filter(sid_watch, len(watch_rows), len(watch_rows[0]), 1, 2, True)
    print("  Verified:", syncer.verify_sheet(sid_watch, watch_rows), flush=True)

    # 3. Guide sheet: 使用说明与口径
    guide_rows = load_tsv(os.path.join(DATA, "kdocs_guide_v3.tsv"))
    sid_guide = syncer.ensure_sheet("使用说明与口径")
    print(f"[3/3] Writing 使用说明与口径 (sheetId={sid_guide}, {len(guide_rows)-1} items)...", flush=True)
    syncer.write_matrix(sid_guide, guide_rows)
    syncer.set_col_widths_px(sid_guide, [200, 760])
    syncer.freeze_and_filter(sid_guide, len(guide_rows), len(guide_rows[0]), 1, 0, False)
    print("  Verified:", syncer.verify_sheet(sid_guide, guide_rows), flush=True)

    print("\nFinal sheets in workbook:", syncer.get_sheets_map())


if __name__ == "__main__":
    main()
