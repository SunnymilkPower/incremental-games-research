# -*- coding: utf-8 -*-
"""把 data/main_table_v3.tsv 同步到金山文档（主表 + 增量精选_v3），并回读校验。

金山单次 update_range_data 的 formula 展开上限 100 项，所以按 3 行 × 29 列 = 87 项分块写入。
用法：
  python tools/sync_kdocs_v3.py [--tsv data/main_table_v3.tsv] [--sheet 主表] [--also 增量精选_v3] [--dry-run]
"""
import argparse
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KDOCS_URL = "https://www.kdocs.cn/l/cgvIBcSOV4za"
DEP = r"F:\寻物游戏更新\_tmp"
sys.path.insert(0, DEP)
import wps  # noqa: E402

ROWS_PER_CALL = 3


def call(client, tool, args):
    r = client.call("tools/call", {"name": tool, "arguments": args})
    if "error" in r:
        raise RuntimeError(f"{tool} MCP error: {r['error']}")
    j = json.loads(r["result"]["content"][0]["text"])
    if j.get("code") not in (0, None):
        raise RuntimeError(f"{tool} API error: {j.get('code')} {j.get('message')}")
    return j


def load_tsv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))


def sheets_map(client):
    info = call(client, "sheet.get_sheets_info", {"url": KDOCS_URL})
    return {s["sheetName"]: s["sheetId"] for s in info["data"]["detail"]["sheetsInfo"]}


def put(client, sid, rows, start_row):
    ncol = max(len(r) for r in rows)
    for i in range(0, len(rows), ROWS_PER_CALL):
        block = [r + [""] * (ncol - len(r)) for r in rows[i:i + ROWS_PER_CALL]]
        r0 = start_row + i
        r1 = r0 + len(block) - 1
        call(client, "sheet.update_range_data", {
            "url": KDOCS_URL, "sheet_id": sid,
            "rangeData": [{
                "rowFrom": r0, "rowTo": r1, "colFrom": 1, "colTo": ncol,
                "formula": block, "opType": "formula",
            }],
        })
        if (i // ROWS_PER_CALL) % 20 == 0:
            print(f"  ... rows {r0}-{r1}")


def clear_extra(client, sid, from_row, to_row, ncol):
    if to_row < from_row:
        return
    for r0 in range(from_row, to_row + 1, ROWS_PER_CALL):
        r1 = min(r0 + ROWS_PER_CALL - 1, to_row)
        call(client, "sheet.update_range_data", {
            "url": KDOCS_URL, "sheet_id": sid,
            "rangeData": [{
                "rowFrom": r0, "rowTo": r1, "colFrom": 1, "colTo": ncol,
                "formula": [[""] * ncol for _ in range(r1 - r0 + 1)], "opType": "formula",
            }],
        })


def read_cells(client, sid, r0, r1, c0, c1):
    d = call(client, "sheet.get_range_data", {
        "url": KDOCS_URL, "sheet_id": sid,
        "range": {"rowFrom": r0, "rowTo": r1, "colFrom": c0, "colTo": c1},
    })
    cells = d.get("data", {}).get("detail", {}).get("rangeData") or []
    out = {}
    for c in cells:
        out[(c["rowFrom"], c["colFrom"])] = c.get("cellText", "")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tsv", "--input", dest="tsv",
                    default=os.path.join(ROOT, "data", "main_table_v3.tsv"))
    ap.add_argument("--url", default=KDOCS_URL, help="兼容 iwf sync-kdocs 调用")
    ap.add_argument("--sheet", default="主表")
    ap.add_argument("--preset-29", action="store_true", help="兼容参数（当前脚本不处理列宽）")
    ap.add_argument("--filter", action="store_true", help="兼容参数")
    ap.add_argument("--allow-protected", action="store_true", help="兼容参数")
    ap.add_argument("--clear-formats", action="store_true", help="兼容参数")
    ap.add_argument("--no-clear", action="store_true", help="兼容参数")
    ap.add_argument("--also", default="增量精选_v3")
    ap.add_argument("--max-old-rows", type=int, default=60, help="清理多余旧行的范围")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    rows = load_tsv(args.tsv)
    ncol = max(len(r) for r in rows)
    print(f"tsv rows: {len(rows)} x {ncol}")
    if args.dry_run:
        return 0

    client = wps.C()
    wps.ensure_session(client)
    smap = sheets_map(client)
    for name in [args.sheet, args.also]:
        if not name:
            continue
        sid = smap.get(name)
        if sid is None:
            raise SystemExit(f"sheet not found: {name}")
        print(f"== {name} (id={sid}) ==")
        put(client, sid, rows, 1)
        clear_extra(client, sid, len(rows) + 1, len(rows) + args.max_old_rows, ncol)
        cells = read_cells(client, sid, 1, 1, 1, min(3, ncol))
        hdr = [cells.get((1, c), "") for c in range(1, min(3, ncol) + 1)]
        tail = read_cells(client, sid, len(rows), len(rows), 1, 1)
        ok = hdr == rows[0][:len(hdr)] and tail.get((len(rows), 1), "") == rows[-1][0]
        print(f"  header={hdr} tail={tail.get((len(rows), 1), '')!r} ok={ok}")
        if not ok:
            raise SystemExit(f"readback mismatch on {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
