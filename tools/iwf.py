#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""iwf — 增量游戏数据与工作流总控（Incremental Workflow Front）。

设计原则
--------
1) 唯一真源：master.json + tracks_config.json + reviews/ 在 data_dir；iwf.py 受 Git 保护。
2) 所有路径来自 iwf.config.json，脚本内不写死盘符。
3) 写操作（ingest / fetch / build）与派生构建分离；ingest 必须 --dry-run 先看。
4) doctor 任何硬红线失败 → 非 0 退出码（旧 validate_master 静默通过的问题在此根治）。
5) 只生成本地草稿，绝不发布；lint 未通过不得 draft。

子命令：status / doctor / ingest / fetch / build / refresh / lint / draft / sync-kdocs
"""
import argparse
import csv
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CONFIG = os.path.join(HERE, "iwf.config.json")
CARD_RE = re.compile(r"AppID:\s*(\d+)")
NUM_RE = re.compile(r"(\d+(?:\.\d+)?)")


# ---------------------------------------------------------------- config / io
def load_config(path=None):
    path = os.path.abspath(path or DEFAULT_CONFIG)
    if not os.path.exists(path):
        die(f"找不到配置文件：{path}")
    cfg = json.load(open(path, encoding="utf-8"))
    base = os.path.dirname(path)

    def rp(p):
        if p is None:
            return None
        p = str(p).replace("\\", "/")
        if re.match(r"^[A-Za-z]:/", p) or p.startswith("//"):
            return os.path.normpath(p)
        return os.path.normpath(os.path.join(base, p))

    for k in ("data_dir", "repo_dir", "briefs_dir", "template_dir", "legacy_scripts_dir"):
        cfg[k] = rp(cfg.get(k))
    cfg["articles_dirs"] = [rp(x) for x in cfg.get("articles_dirs", [])]
    cfg["extra_masters"] = [rp(x) for x in cfg.get("extra_masters", [])]
    cfg["extra_reviews_dirs"] = [rp(x) for x in cfg.get("extra_reviews_dirs", [])]
    cfg["mirror_files"] = list(cfg.get("mirror_files", []))
    kd = cfg.get("kdocs") or {}
    kd["script"] = rp(kd.get("script"))
    kd["external_client_dir"] = rp(kd.get("external_client_dir"))
    cfg["kdocs"] = kd
    cfg["config_path"] = path
    return cfg


def die(msg, code=2):
    print(f"[iwf][ERROR] {msg}", file=sys.stderr)
    sys.exit(code)


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def pdata(cfg, *parts):
    return os.path.join(cfg["data_dir"], *parts)


def rel(p, base):
    try:
        return os.path.relpath(p, base)
    except ValueError:
        return p


def load_script(path, overrides=None, name=None):
    """按文件路径加载旧脚本模块，并覆盖其模块级路径常量（消除写死 ROOT）。"""
    if not os.path.exists(path):
        die(f"找不到被复用的脚本：{path}")
    modname = name or ("iwf_reuse_" + re.sub(r"\W+", "_", os.path.basename(path)))
    spec = importlib.util.spec_from_file_location(modname, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[modname] = mod
    spec.loader.exec_module(mod)
    for k, v in (overrides or {}).items():
        if not hasattr(mod, k):
            die(f"{os.path.basename(path)} 缺少预期常量 {k}，拒绝用错版本脚本")
        setattr(mod, k, v)
    return mod


# ---------------------------------------------------------------- 数据读取
def load_master(cfg):
    p = pdata(cfg, "master.json")
    if not os.path.exists(p):
        die(f"master.json 不存在：{p}")
    doc = read_json(p)
    games = doc.get("games") or []
    return doc, games


def load_tracks(cfg):
    p = pdata(cfg, "tracks_config.json")
    if not os.path.exists(p):
        return {"tracks": {}}
    return read_json(p)


def track_map(tracks_doc):
    out = {}
    for tk, tv in (tracks_doc.get("tracks") or {}).items():
        for a in tv.get("appids") or []:
            out.setdefault(str(a), []).append(tk)
    return out


def scan_articles(cfg):
    """成稿 → {appid: [文件名...]}，以正文内嵌卡片 AppID 注释为准。"""
    seen = OrderedDict()
    per_file = OrderedDict()
    for d in cfg["articles_dirs"]:
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.lower().endswith(".md"):
                continue
            txt = open(os.path.join(d, fn), encoding="utf-8", errors="replace").read()
            ids = CARD_RE.findall(txt)
            per_file[fn] = ids
            for a in ids:
                seen.setdefault(a, []).append(fn)
    return seen, per_file


def scan_table(cfg):
    p = pdata(cfg, "main_table_v3.tsv")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    valid, shell = 0, 0
    for r in rows:
        if NUM_RE.search((r.get("全语言评测数") or "").strip()):
            valid += 1
        else:
            shell += 1
    return {"path": p, "rows": rows, "valid": valid, "shell": shell}


def scan_reviews(cfg):
    d = pdata(cfg, "reviews")
    out = set()
    if os.path.isdir(d):
        for fn in os.listdir(d):
            if fn.endswith(".json"):
                out.add(fn[:-5])
    return out


def sha256(path):
    import hashlib

    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- status
def cmd_status(cfg, args):
    doc, games = load_master(cfg)
    mids = [str(g.get("appid")) for g in games]
    written, _per_file = scan_articles(cfg)
    tracks = load_tracks(cfg)
    tmap = track_map(tracks)
    table = scan_table(cfg)
    reviews = scan_reviews(cfg)

    print("=" * 66)
    print("iwf status · 增量游戏真源看板")
    print("=" * 66)
    print(f"配置      : {cfg['config_path']}")
    print(f"真源数据  : {cfg['data_dir']}")
    print(f"master    : {len(mids)} 款（ok={sum(1 for g in games if g.get('fetch_ok'))}）")
    print(f"成稿      : {len(written)} 个唯一 AppID，来自 {len(cfg['articles_dirs'])} 个目录")
    print(f"评论样本  : {len(reviews & set(mids))} 款已有分层评论")
    if table:
        print(f"主表      : {len(table['rows'])} 行（有评测数 {table['valid']} / 空壳 {table['shell']}）")
    else:
        print("主表      : 未生成")

    print("-" * 66)
    print(f"{'赛道':<26}{'总数':>6}{'已写':>6}{'未写':>6}")
    for tk, tv in (tracks.get("tracks") or {}).items():
        ids = [str(a) for a in tv.get("appids") or []]
        w = sum(1 for a in ids if a in written)
        print(f"{tk:<26}{len(ids):>6}{w:>6}{len(ids) - w:>6}")
    untracked = [a for a in mids if a not in tmap]
    print(f"{'(未分赛道)':<24}{len(untracked):>6}"
          f"{sum(1 for a in untracked if a in written):>6}"
          f"{sum(1 for a in untracked if a not in written):>6}")

    drift = [a for a in written if a not in set(mids)]
    if drift:
        print("-" * 66)
        print(f"[!] 成稿里有 {len(drift)} 款不在 master：{', '.join(sorted(drift))}")
    ghost = [a for a in tmap if a not in set(mids)]
    if ghost:
        print(f"[!] tracks 引用了 {len(ghost)} 个 master 不存在的 AppID：{', '.join(sorted(ghost))}")
    print("=" * 66)
    if args.json:
        print(json.dumps({
            "master_total": len(mids),
            "written": len(written),
            "drift_written_not_in_master": sorted(drift),
            "ghost_tracks": sorted(ghost),
            "untracked": len(untracked),
            "table": {"rows": len(table["rows"]), "valid": table["valid"], "shell": table["shell"]} if table else None,
            "reviews": len(reviews),
        }, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------- doctor
def cmd_doctor(cfg, args):
    doc, games = load_master(cfg)
    mids = [str(g.get("appid")) for g in games]
    mset = set(mids)
    tracks = load_tracks(cfg)
    tmap = track_map(tracks)
    written, per_file = scan_articles(cfg)
    table = scan_table(cfg)
    reviews = scan_reviews(cfg)

    hard, warn = [], []
    checks = []

    def add(level, code, msg, items=None):
        rec = {"level": level, "code": code, "msg": msg, "items": items or []}
        (hard if level == "HARD" else warn).append(rec)
        checks.append(rec)

    # 1. master 内部
    dup = [a for a, c in Counter(mids).items() if c > 1]
    add("HARD" if dup else "PASS", "duplicate_appid", f"master 主键重复 {len(dup)} 个", dup)

    bad_url = []
    for g in games:
        m = re.search(r"/app/(\d+)/", g.get("url") or "")
        if not m or m.group(1) != str(g.get("appid")):
            bad_url.append(str(g.get("appid")))
    add("HARD" if bad_url else "PASS", "url_appid_mismatch", f"URL 与 AppID 错配 {len(bad_url)} 个", bad_url)

    failed = [str(g.get("appid")) for g in games if not g.get("fetch_ok")]
    add("HARD" if failed else "PASS", "fetch_failed", f"抓取失败 {len(failed)} 个", failed)

    missing = []
    for g in games:
        miss = [k for k in ("name", "all_total", "all_pct", "release_date")
                if g.get(k) in (None, "")]
        if not g.get("is_free") and not g.get("coming_soon") and g.get("price_initial_cny") is None:
            miss.append("price_initial_cny")
        if miss:
            missing.append(f"{g.get('appid')}:{','.join(miss)}")
    add("HARD" if missing else "PASS", "missing_required_field", f"缺必需字段 {len(missing)} 个", missing)

    # 1b. release 口径（v3.3 合并项：EA/即将发售不伪造首发年）
    bad_state = []
    for g in games:
        st = g.get("release_state")
        if st not in ("released", "early_access", "coming_soon"):
            bad_state.append(f"{g.get('appid')}:state={st}")
        elif st == "early_access" and not g.get("ea_since"):
            bad_state.append(f"{g.get('appid')}:ea_since 缺失")
        elif g.get("coming_soon") and st != "coming_soon":
            bad_state.append(f"{g.get('appid')}:coming_soon 与 state 不一致")
    add("WARN" if bad_state else "PASS", "release_state_missing",
        f"release 口径缺失/不一致 {len(bad_state)} 款（先跑 iwf fetch --part annotate）", bad_state)

    # 2. 成稿 ↔ master（五方对账第一处）
    drift = sorted([a for a in written if a not in mset])
    add("HARD" if drift else "PASS", "written_not_in_master",
        f"成稿已写但 master 未收录 {len(drift)} 款（数据源漏登记）", drift)

    # 3. tracks ↔ master
    ghost = sorted([a for a in tmap if a not in mset])
    add("HARD" if ghost else "PASS", "tracks_ghost_appid",
        f"tracks 引用 master 不存在的 AppID {len(ghost)} 个", ghost)

    excluded = set(str(a) for a in ((tracks.get("tracks", {}).get("excluded_misclassified", {}) or {}).get("appids") or []))
    untracked = sorted([a for a in mids if a not in tmap])
    by_id = {str(g.get("appid")): g for g in games}
    untracked_high = [a for a in untracked
                      if (by_id[a].get("all_pct") or 0) >= 80 and (by_id[a].get("all_total") or 0) >= 100]
    untracked_low = [a for a in untracked if a not in set(untracked_high)]
    add("HARD" if untracked_high else "PASS", "master_untracked_high",
        f"master 中 ≥80% 且 ≥100 评却未分赛道 {len(untracked_high)} 款（漏分池）", untracked_high)
    add("WARN" if untracked_low else "PASS", "master_untracked_low",
        f"master 中未分赛道 {len(untracked_low)} 款（low_score_filtered 低分过滤池/待定，非阻塞）", untracked_low)

    # 4. 主表 ↔ master
    if table:
        tids = [(r.get("AppID") or "").strip() for r in table["rows"]]
        out_of_master = [a for a, r in zip(tids, table["rows"])
                         if NUM_RE.search((r.get("全语言评测数") or "")) and a and a not in mset]
        add("HARD" if out_of_master else "PASS", "table_row_not_in_master",
            f"主表有真实评测数但 master 未收录 {len(out_of_master)} 行", out_of_master)
        add("WARN", "table_shell_rows", f"主表空壳行（待补评数）{table['shell']} 行（不等于可写候选，需先取数）")
    else:
        add("WARN", "table_missing", "主表尚未生成")

    # 5. reviews 覆盖
    need_rev = []
    for g in games:
        a = str(g.get("appid"))
        if a in excluded or g.get("type") != "game" or not g.get("fetch_ok"):
            continue
        if (g.get("all_pct") or 0) >= 80 and (g.get("all_total") or 0) >= 100 and a not in reviews:
            need_rev.append(a)
    add("WARN" if need_rev else "PASS", "reviews_missing",
        f"合格游戏缺分层评论 {len(need_rev)} 款", need_rev)

    # 6. 简中分化
    scdiv = [f"{g['appid']}:{g.get('sc_vs_all_gap')}" for g in games
             if g.get("sc_vs_all_gap") is not None and g["sc_vs_all_gap"] <= -10]
    add("WARN" if scdiv else "PASS", "sc_divergence", f"简中低于全语言 ≥10 点 {len(scdiv)} 款", scdiv)

    # 6b. 评论样本健康（v3_validate 合并项）：0 好评，或总差评 ≥30 却 0 差评
    need_set = set(written_appids(cfg))
    rev_bad = []
    for a in sorted(need_set):
        p = pdata(cfg, "reviews", f"{a}.json")
        if not os.path.exists(p):
            continue
        try:
            rv = read_json(p)
        except Exception as e:
            rev_bad.append(f"{a}:unreadable:{str(e)[:40]}")
            continue
        g = by_id.get(a) or {}
        if int(rv.get("pos_count") or 0) == 0:
            rev_bad.append(f"{a}:0_positive")
        elif int(rv.get("neg_count") or 0) == 0 and int(g.get("all_down") or 0) >= 30:
            rev_bad.append(f"{a}:0_negative_despite_{g.get('all_down')}_downs")
    add("WARN" if rev_bad else "PASS", "review_sample_health",
        f"分层评论样本异常 {len(rev_bad)} 款（0 好评 / 0 差评）", rev_bad)

    # 6c. 低样本高分应分流观察池（v3_validate 合并项）
    watch = set(str(a) for a in ((tracks.get("tracks", {}).get("watchlist_low_sample", {}) or {}).get("appids") or []))
    should_watch = []
    for g in games:
        a = str(g.get("appid"))
        if a in excluded or a in watch or g.get("type") != "game":
            continue
        if (g.get("all_pct") or 0) >= 80 and (g.get("all_total") or 0) < 100:
            should_watch.append(a)
    add("WARN" if should_watch else "PASS", "low_sample_untracked",
        f"≥80% 但 <100 评未入观察池 {len(should_watch)} 款", should_watch)

    # 6d. 从 below80 救回的高分作品（信息项）
    rescued = [f"{g.get('appid')}:{g.get('all_pct')}"
               for g in games if g.get("orig_tier") == "below80" and (g.get("all_pct") or 0) >= 80]
    add("WARN" if rescued else "PASS", "rescued_from_below80",
        f"旧库 below80 但现 ≥80% 救回 {len(rescued)} 款", rescued)

    # 7. demo / 非正式版
    demos = []
    for g in games:
        nm = g.get("name") or ""
        if g.get("type") != "game" or re.search(r"\b(demo|prologue|playtest)\b", nm, re.I):
            tag = "excluded" if str(g.get("appid")) in excluded else "IN_MASTER"
            demos.append(f"{g.get('appid')}:{tag}")
    add("WARN" if demos else "PASS", "demo_or_nongame", f"master 内 Demo/非游戏 {len(demos)} 款", demos)

    # 8. 镜像漂移（repo/data vs data_dir）
    if not args.data_only and cfg["repo_dir"]:
        mirror = os.path.join(cfg["repo_dir"], "data")
        diffs = []
        for fn in cfg["mirror_files"]:
            a = os.path.join(cfg["data_dir"], fn)
            b = os.path.join(mirror, fn)
            if os.path.exists(a) and os.path.exists(b):
                if sha256(a) != sha256(b):
                    diffs.append(fn)
            elif os.path.exists(a) != os.path.exists(b):
                diffs.append(fn + "(仅一侧存在)")
        add("WARN" if diffs else "PASS", "mirror_drift",
            f"repo/data 镜像与真源不一致 {len(diffs)} 个文件", diffs)

    # 成稿逐篇款数（信息项）
    info = {fn: len(ids) for fn, ids in per_file.items()}

    if args.json:
        print(json.dumps({"hard": hard, "warn": warn, "info": info}, ensure_ascii=False, indent=1))
    else:
        print("=" * 66)
        print("iwf doctor · 硬门禁 + 五方对账")
        print("=" * 66)
        for rec in checks:
            mark = {"HARD": "FAIL", "WARN": "WARN", "PASS": "PASS"}[rec["level"]]
            print(f"[{mark}] {rec['code']:<28} {rec['msg']}")
            if rec["level"] == "HARD" and rec["items"]:
                for it in rec["items"][:20]:
                    print(f"         - {it}")
                if len(rec["items"]) > 20:
                    print(f"         ... 另 {len(rec['items']) - 20} 项")
        print("-" * 66)
        print("成稿款数: " + " | ".join(f"{fn}:{n}" for fn, n in info.items()))
        print(f"HARD_FAILURES={len(hard)}  WARNINGS={len(warn)}")
        print("=" * 66)
    return 0 if not hard else 1


# ---------------------------------------------------------------- ingest
def median_hours_of(cfg, appid):
    for d in [pdata(cfg, "reviews")] + list(cfg["extra_reviews_dirs"]):
        p = os.path.join(d, f"{appid}.json")
        if os.path.exists(p):
            try:
                rv = read_json(p)
            except Exception:
                continue
            for k in ("sample_median_hours", "median_hours"):
                if rv.get(k) is not None:
                    return rv.get(k), p
    return None, None


def propose_track(g, med_hours):
    genres = " ".join(g.get("genres") or [])
    name = (g.get("name") or "").lower()
    if "桌面" in genres or "desktop" in name:
        return "desktop_idle", "名称/类型命中桌面伴侣"
    total = g.get("all_total") or 0
    if med_hours is not None:
        if med_hours >= 15:
            return "long_incremental", f"评论样本中位时长 {med_hours}h ≥15h"
        return "short_active", f"评论样本中位时长 {med_hours}h <15h"
    if total >= 3000:
        return "long_incremental", f"评测数 {total} 偏大，暂按长线"
    return "short_active", f"评测数 {total}，暂按短篇"


def cmd_ingest(cfg, args):
    doc, games = load_master(cfg)
    mids = {str(g.get("appid")) for g in games}
    tracks = load_tracks(cfg)
    written, _ = scan_articles(cfg)

    extras = args.extras or cfg["extra_masters"]
    if not extras:
        die("配置里没有 extra_masters，也没有传 --extras")

    new_games, dup_inside, already = [], [], []
    for path in extras:
        if not os.path.exists(path):
            die(f"extra master 不存在：{path}")
        d = read_json(path)
        tag = os.path.splitext(os.path.basename(path))[0]
        for g in d.get("games") or []:
            a = str(g.get("appid"))
            g = dict(g)
            g.setdefault("source", tag)
            if a in mids:
                already.append(a)
            elif a in {str(x.get("appid")) for x in new_games}:
                dup_inside.append(a)
            else:
                new_games.append(g)

    print("=" * 66)
    print(f"iwf ingest · {'DRY-RUN（不落盘）' if args.dry_run else '正式写入'}")
    print("=" * 66)
    print(f"extra 批次: {', '.join(os.path.basename(p) for p in extras)}")
    print(f"待合并 {len(new_games)} 款 | 已在 master 跳过 {len(already)} 款 | 批次内重复 {len(dup_inside)} 款")

    plan = {}
    if args.plan:
        plan = read_json(args.plan)
        plan = {str(k): v for k, v in plan.items()}

    print("-" * 66)
    descs = {tk: (tv.get("desc") or tv.get("title") or "") for tk, tv in (tracks.get("tracks") or {}).items()}
    for tk, ds in descs.items():
        if ds:
            print(f"  [{tk}] {ds[:88]}")
    print("-" * 66)
    print(f"{'AppID':<9}{'游戏名':<30}{'价格':>6}{'好评率':>7}{'评测':>8}{'时长':>9}  {'已写':<5}{'建议赛道'}")
    rows = []
    for g in new_games:
        a = str(g.get("appid"))
        mh, rvpath = median_hours_of(cfg, a)
        sug, why = propose_track(g, mh)
        final = plan.get(a, sug)
        price = "免费" if g.get("is_free") else f"¥{g.get('price_final_cny')}"
        w = ",".join(sorted({fn[:2] for fn in written.get(a, [])})) or "-"
        rows.append((a, g.get("name"), price, g.get("all_pct"), g.get("all_total"), mh, w, final, why,
                     bool(rvpath), plan.get(a)))
        mhs = (f"{mh:.1f}h" if isinstance(mh, (int, float)) else (str(mh) + "h" if mh is not None else "-"))
        print(f"{a:<9}{(g.get('name') or '')[:28]:<30}{price:>6}"
              f"{(g.get('all_pct') or 0):>6.1f}%{(g.get('all_total') or 0):>8}"
              f"{mhs:>9}  {w:<5}{final}"
              f"{'' if a in plan else '（建议）'}")

    missing_plan = [r[0] for r in rows if args.plan and r[0] not in plan]
    no_rev = [r[0] for r in rows if not r[9]]

    print("-" * 66)
    print(f"评论样本: 有 {len(rows) - len(no_rev)} / {len(rows)}" + (f"，缺: {', '.join(no_rev)}" if no_rev else ""))
    if args.plan and missing_plan:
        print(f"[!] plan 缺少 {len(missing_plan)} 款归属：{', '.join(missing_plan)}")
    print("提示：正式写入需 --plan <appid→赛道>.json；写入后请跑 build + doctor。")

    if args.dry_run:
        print("DRY-RUN 结束，未修改任何文件。")
        return 0 if not (args.plan and missing_plan) else 1

    if not args.plan:
        die("正式写入必须提供 --plan（先 --dry-run 让架构师核对每款赛道）")
    if missing_plan:
        die(f"plan 不完整，缺 {len(missing_plan)} 款归属，拒绝写入")

    # 合并 master
    merged = list(games) + new_games
    doc["games"] = merged
    doc["total"] = len(merged)
    doc["ok_count"] = sum(1 for g in merged if g.get("fetch_ok"))
    doc["generated_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    write_json(pdata(cfg, "master.json"), doc)

    # 合并 tracks
    for a, tk in plan.items():
        if a not in {str(x.get("appid")) for x in new_games}:
            continue
        tv = tracks.setdefault("tracks", {}).setdefault(tk, {"title": tk, "desc": "", "appids": []})
        ids = [str(x) for x in tv.setdefault("appids", [])]
        if a not in ids:
            ids.append(a)
        tv["appids"] = ids
    write_json(pdata(cfg, "tracks_config.json"), tracks)

    # 同步评论样本
    copied = []
    for a in [str(g.get("appid")) for g in new_games]:
        for d in cfg["extra_reviews_dirs"]:
            src = os.path.join(d, f"{a}.json")
            if os.path.exists(src):
                dst = pdata(cfg, "reviews", f"{a}.json")
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy2(src, dst)
                copied.append(a)
                break

    log = {
        "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
        "extras": [os.path.basename(p) for p in extras],
        "added": [{"appid": a, "track": plan[a], "source": next(
            (str(g.get("source")) for g in new_games if str(g.get("appid")) == a), "")} for a in plan],
        "skipped_existing": already,
        "reviews_copied": copied,
    }
    write_json(pdata(cfg, "merge_log.json"), log)
    print(f"已写入 master.json（{len(merged)} 款）、tracks_config.json、reviews/{len(copied)} 个样本、merge_log.json")
    return 0


# ---------------------------------------------------------------- fetch / build
def _proxy_env(cfg):
    """给子进程注入本地代理（Steam 直连不通；代理来自配置，不写死端口）。"""
    proxy = ((cfg.get("network") or {}).get("proxy") or "").strip()
    env = dict(os.environ)
    if proxy:
        for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY"):
            env[k] = proxy
    return env


def _run_step(cmd, env=None, title=""):
    if title:
        print(f"$ {title}", flush=True)
    p = subprocess.run(cmd, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = ((p.stdout or "") + (p.stderr or "")).strip()
    if out:
        print("\n".join(out.splitlines()[-30:]), flush=True)
    if p.returncode != 0:
        die(f"子进程失败（退出码 {p.returncode}）：{' '.join(cmd)}")


def written_appids(cfg):
    """写名单 = 长线 / 短篇 / 桌面常驻 三池（观察池与排除池不抓评论配额）。"""
    tracks = load_tracks(cfg).get("tracks") or {}
    out = []
    for tk in ("long_incremental", "short_active", "desktop_idle"):
        for a in (tracks.get(tk) or {}).get("appids") or []:
            a = str(a)
            if a not in out:
                out.append(a)
    return out


def fetch_candidates_path(cfg):
    """候选 = candidates.json ∪ master.json 的 AppID（ingest 只写 master 时也不丢）。"""
    cand_path = pdata(cfg, "candidates.json")
    raw = read_json(cand_path) if os.path.exists(cand_path) else {"candidates": []}
    items = raw.get("candidates") if isinstance(raw, dict) else raw
    items = [dict(it) if isinstance(it, dict) else {"appid": str(it)} for it in (items or [])]
    seen = {str(it.get("appid")) for it in items}
    mpath = pdata(cfg, "master.json")
    if os.path.exists(mpath):
        for g in read_json(mpath).get("games", []):
            aid = str(g.get("appid") or "")
            if aid and aid not in seen:
                items.append({"appid": aid,
                              "orig_name": g.get("name") or "",
                              "source": g.get("source") or "master_only"})
                seen.add(aid)
    out = pdata(cfg, "_cache_meta", "fetch_candidates.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    write_json(out, {"candidates": items})
    return out


def annotate_master(cfg, path=None):
    """补 release 口径：released / early_access / coming_soon；EA 记录上线日，不伪造首发年。"""
    path = path or pdata(cfg, "master.json")
    doc = read_json(path)
    changed = 0
    for g in doc.get("games", []):
        date = (g.get("release_date") or "").strip()
        year = g.get("release_year")
        state = ("coming_soon" if g.get("coming_soon")
                 else "early_access" if g.get("is_early_access") else "released")
        new = {
            "release_state": state,
            "first_steam_release": (str(year) if year else None),
            "ea_since": (date if state == "early_access" and date else None),
            "release_year_source": "steam_release_date",
        }
        for k, v in new.items():
            if g.get(k) != v:
                g[k] = v
                changed += 1
    write_json(path, doc)
    return changed


def cmd_fetch(cfg, args):
    if args.part == "annotate":
        n = annotate_master(cfg)
        print(f"release 口径字段已更新 {n} 处 → {pdata(cfg, 'master.json')}")
        return 0
    parts = ["master", "reviews"] if args.part == "all" else [args.part]
    v3dir = os.path.join(HERE, "v3")
    env = _proxy_env(cfg)
    workers = str(int(cfg.get("fetch_workers", 5)))
    for part in parts:
        if part == "master":
            print("== fetch master（v3.3 双口径：appdetails + histogram + 商店页）==")
            master = pdata(cfg, "master.json")
            backup = pdata(cfg, "backups", f"master_before_fetch_{time.strftime('%Y%m%d_%H%M%S')}.json")
            os.makedirs(os.path.dirname(backup), exist_ok=True)
            if os.path.exists(master):
                shutil.copy2(master, backup)
            _run_step([
                sys.executable, os.path.join(v3dir, "steam_master.py"),
                "--candidates", fetch_candidates_path(cfg),
                "--output", master,
                "--cache-dir", pdata(cfg, "_cache_meta"),
                "--workers", workers,
            ], env, "v3 steam_master")
            n = annotate_master(cfg)
            print(f"release 口径字段已补 {n} 处")
        elif part == "reviews":
            print("== fetch reviews（v3.3 分层：HTMLParser 去嵌套徽章 + 简中优先）==")
            appids = [a.strip() for a in (args.appids or "").split(",") if a.strip()] or written_appids(cfg)
            if not appids:
                die("写名单为空：先检查 tracks_config.json")
            _run_step([
                sys.executable, os.path.join(v3dir, "reviews_stratified.py"),
                "--master", pdata(cfg, "master.json"),
                "--out-dir", pdata(cfg, "reviews"),
                "--pos", str(int(cfg.get("reviews_pos", 10))),
                "--neg", str(int(cfg.get("reviews_neg", 8))),
                "--min-pct", "0",
                "--workers", workers,
                "--appid", ",".join(appids),
            ], env, "v3 reviews_stratified")
    return 0


def cmd_tracks(cfg, args):
    """按 plan 把已收录 AppID 归入赛道（幂等，不碰 master）。"""
    tracks = load_tracks(cfg)
    tmap = tracks.setdefault("tracks", {})
    plan = read_json(args.assign) if args.assign else {}
    plan = {str(k): str(v) for k, v in plan.items()}
    if not plan:
        die("tracks --assign <appid→赛道>.json 不能为空")
    master = {str(g.get("appid")) for g in load_master(cfg)[1]}
    unknown = [a for a in plan if a not in master]
    if unknown:
        die(f"以下 AppID 不在 master，先 fetch/ingest：{', '.join(unknown[:8])}")
    added = {}
    for a, tk in plan.items():
        tv = tmap.setdefault(tk, {"title": tk, "desc": "", "appids": []})
        ids = [str(x) for x in tv.setdefault("appids", [])]
        if a not in ids:
            ids.append(a)
            added.setdefault(tk, []).append(a)
        tv["appids"] = ids
    write_json(pdata(cfg, "tracks_config.json"), tracks)
    log_path = pdata(cfg, "merge_log.json")
    log = read_json(log_path) if os.path.exists(log_path) else {}
    log.setdefault("track_assignments", []).append(
        {"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
         "added": {k: len(v) for k, v in added.items()}})
    write_json(log_path, log)
    for tk in sorted(tmap):
        print(f"  [{tk}] {len(tmap[tk].get('appids') or [])} 款")
    print(f"新增归属 {sum(len(v) for v in added.values())} 款：{ {k: len(v) for k, v in added.items()} }")
    return 0


def cmd_build(cfg, args):
    scripts = cfg["legacy_scripts_dir"]
    parts = ["tracks", "table"] if args.part == "all" else [args.part]
    for part in parts:
        if part in ("tracks", "briefs"):
            print("== build tracks + briefs ==")
            mod = load_script(os.path.join(scripts, "build_tracks_and_briefs.py"), {
                "ROOT": cfg["repo_dir"],
                "MASTER_PATH": pdata(cfg, "master.json"),
                "TRACKS_PATH": pdata(cfg, "tracks_config.json"),
                "REV_DIR": pdata(cfg, "reviews"),
                "BRIEFS_DIR": cfg["briefs_dir"],
            })
            mod.main()
        elif part == "table":
            print("== build main_table_v3 ==")
            mod = load_script(os.path.join(scripts, "build_main_table_v3.py"), {
                "ROOT": cfg["repo_dir"],
                "DATA": cfg["data_dir"],
                "BACKUP_FULL": pdata(cfg, "backups", "kdocs_main_829_with_appids.json"),
                "HIST_CACHE": pdata(cfg, "_cache_hist_all.json"),
            })
            mod.main()
    return 0


def cmd_refresh(cfg, args):
    cmd_fetch(cfg, argparse.Namespace(part="all"))
    rc = cmd_doctor(cfg, argparse.Namespace(data_only=True, json=False))
    if rc != 0:
        print("[iwf] doctor 硬门禁未通过，停止 refresh 后续构建", file=sys.stderr)
        return rc
    cmd_build(cfg, argparse.Namespace(part="all"))
    return 0


# ---------------------------------------------------------------- lint / draft / kdocs
def lint_targets(cfg, target):
    if os.path.isdir(target):
        return [os.path.join(target, fn) for fn in sorted(os.listdir(target)) if fn.lower().endswith(".md")]
    return [target]


def cmd_lint(cfg, args):
    lint_py = os.path.join(cfg["template_dir"], "v3_lint.py")
    if not os.path.exists(lint_py):
        die(f"找不到 v3_lint.py：{lint_py}")
    targets = lint_targets(cfg, args.target)
    worst = 0
    results = []
    for path in targets:
        cmd = [sys.executable, lint_py, path]
        if args.tier:
            cmd += ["--tier", args.tier]
        if args.strict:
            cmd.append("--strict")
        if args.json:
            cmd.append("--json")
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        rc = p.returncode
        worst = max(worst, rc)
        out = p.stdout or ""
        npass = len(re.findall(r"\[PASS\]\s*\d+\.", out))
        nfail = len(re.findall(r"\[(?:FAIL|ERROR|HARD)\]", out))
        results.append((path, rc, npass, nfail))
        print(f"[{'PASS' if rc == 0 else 'FAIL'}] {os.path.basename(path)}  条目 PASS={npass} FAIL={nfail}")
    print(f"lint 汇总: {sum(1 for r in results if r[1] == 0)}/{len(results)} 篇通过，"
          f"条目 PASS={sum(r[2] for r in results)} FAIL={sum(r[3] for r in results)}，退出码 {worst}")
    return worst


def cmd_draft(cfg, args):
    if not args.skip_lint:
        rc = cmd_lint(cfg, argparse.Namespace(target=args.md, tier=args.tier, strict=args.strict, json=False))
        if rc != 0:
            print("[iwf] lint 未通过，已中断 draft（仅生成本地草稿，绝不发布）", file=sys.stderr)
            return rc
    draft_py = os.path.join(cfg["template_dir"], "md_to_xhh_draft.py")
    if not os.path.exists(draft_py):
        die(f"找不到 md_to_xhh_draft.py：{draft_py}")
    out_dir = args.out_dir or os.path.join(cfg["repo_dir"], "drafts", time.strftime("%Y%m%d-%H%M%S"))
    os.makedirs(out_dir, exist_ok=True)
    cmd = [sys.executable, draft_py, args.md, "--out-dir", out_dir]
    if args.space:
        cmd += ["--space", args.space]
    if args.draft_id:
        cmd += ["--draft-id", args.draft_id]
    print(f"== draft → {out_dir}（只生成草稿，不发布） ==")
    return subprocess.run(cmd).returncode


def cmd_sync_kdocs(cfg, args):
    kd = cfg["kdocs"]
    script = kd.get("script")
    if not script or not os.path.exists(script):
        die(f"kdocs 同步脚本未配置或不存在：{script}（请在 iwf.config.json 的 kdocs.script 中指定）")
    dep = kd.get("external_client_dir")
    if dep and not os.path.isdir(dep):
        die(f"kdocs 外部依赖目录不存在：{dep}。请在 iwf.config.json 的 kdocs.external_client_dir 修正，勿写死旧路径。")
    inp = args.input or pdata(cfg, "main_table_v3.tsv")
    if not os.path.exists(inp):
        die(f"待同步数据不存在：{inp}")
    cmd = [sys.executable, script]
    if kd.get("url"):
        cmd += ["--url", kd["url"]]
    cmd += ["--input", inp]
    if args.sheet:
        cmd += ["--sheet", args.sheet]
    if args.allow_protected:
        cmd += ["--allow-protected"]
    if args.preset_29:
        cmd += ["--preset-29"]
    if args.filter:
        cmd += ["--filter"]
    if args.clear_formats:
        cmd += ["--clear-formats"]
    if args.no_clear:
        cmd += ["--no-clear"]
    print(f"== sync-kdocs: {os.path.basename(inp)} -> {kd.get('url')} ==")
    env = os.environ.copy()
    tok = os.path.join(dep, "wps_token.json") if dep else ""
    if tok and os.path.exists(tok):
        env["WPS_TOKEN"] = tok
    return subprocess.run(cmd, env=env).returncode


# ---------------------------------------------------------------- CLI
def build_parser():
    p = argparse.ArgumentParser(prog="iwf", description="增量游戏数据与工作流总控")
    p.add_argument("--config", default=None, help="配置文件路径（默认 tools/iwf.config.json）")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("status", help="看板：真源/成稿/赛道/主表/评论")
    s.add_argument("--json", action="store_true")
    s.set_defaults(func=cmd_status)

    d = sub.add_parser("doctor", help="硬门禁 + 五方对账（失败非 0 退出）")
    d.add_argument("--data-only", action="store_true", help="只查数据侧，跳过镜像比对")
    d.add_argument("--json", action="store_true")
    d.set_defaults(func=cmd_doctor)

    i = sub.add_parser("ingest", help="幂等合并 extra master（默认要求 --dry-run 预演）")
    i.add_argument("--dry-run", action="store_true")
    i.add_argument("--extras", nargs="*", help="额外 master 文件列表（默认取配置）")
    i.add_argument("--plan", help="appid→赛道 的 JSON 映射，正式写入必填")
    i.set_defaults(func=cmd_ingest)

    f = sub.add_parser("fetch", help="抓取：master / reviews / annotate / all")
    f.add_argument("--part", choices=["master", "reviews", "annotate", "all"], default="all")
    f.add_argument("--appids", default="", help="reviews 可指定 AppID 逗号列表（默认取写名单）")
    f.set_defaults(func=cmd_fetch)

    b = sub.add_parser("build", help="派生构建：tracks / briefs / table / all")
    b.add_argument("--part", choices=["tracks", "briefs", "table", "all"], default="all")
    b.set_defaults(func=cmd_build)

    r = sub.add_parser("refresh", help="fetch → doctor --data-only → build")
    r.set_defaults(func=cmd_refresh)

    l = sub.add_parser("lint", help="调用 v3_lint.py 批量/单篇检查")
    l.add_argument("target", help="md 文件或目录")
    l.add_argument("--tier", default=None, help="S=280-420 / A=200-320 / B=100-180 字；缺省按字数自动归档")
    l.add_argument("--strict", action="store_true")
    l.add_argument("--json", action="store_true")
    l.set_defaults(func=cmd_lint)

    dr = sub.add_parser("draft", help="lint 通过后编译小黑盒草稿（绝不发布）")
    dr.add_argument("md", help="md 文件")
    dr.add_argument("--out-dir", default=None)
    dr.add_argument("--space", default=None)
    dr.add_argument("--draft-id", default=None)
    dr.add_argument("--tier", default=None)
    dr.add_argument("--strict", action="store_true")
    dr.add_argument("--skip-lint", action="store_true")
    dr.set_defaults(func=cmd_draft)

    tk = sub.add_parser("tracks", help="把已收录 AppID 归入赛道（幂等）")
    tk.add_argument("--assign", required=True, help="appid→赛道 JSON")
    tk.set_defaults(func=cmd_tracks)

    k = sub.add_parser("sync-kdocs", help="同步主表到金山文档（路径来自配置）")
    k.add_argument("--input", default=None)
    k.add_argument("--sheet", default=None)
    k.add_argument("--allow-protected", action="store_true")
    k.add_argument("--preset-29", action="store_true", help="套用 v3.3 29 列列宽与静态配色")
    k.add_argument("--filter", action="store_true", help="写入后开启自动筛选")
    k.add_argument("--clear-formats", action="store_true", help="清空时一并清旧格式与批注")
    k.add_argument("--no-clear", action="store_true", help="不清空旧内容，直接覆盖写入")
    k.set_defaults(func=cmd_sync_kdocs)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    cfg = load_config(args.config)
    return args.func(cfg, args)


if __name__ == "__main__":
    sys.exit(main())
