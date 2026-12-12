# 增量游戏社区资料库与小黑盒推荐工作流（v3.0 重构版）

面向 Steam 增量游戏（Incremental / Idle）的自动化资料库与小黑盒文章生产体系。v3.0 完成全量数据重构：改用 Steam 官方 JSON 双口径抓取（全语言 + 简中）、10 好评 + 8 差评分层采样、SteamDB Rating 贝叶斯排序、补齐 2024–2025 缺失头部作品，并建立独立撰稿 + 毒舌审校六红线闭环。

## 核心入口

- **分赛道榜单与四篇小黑盒专题规划**：`data/tracks_summary.md`（按长线多层转生 / 短篇主动爽游 / 桌面常驻伴侣 / 冷门观察池 清晰分轨）
- **硬门禁质检报告**：`data/validation_report.md`（110 款候选池：0 重复、0 错配、0 评论样本告警）
- **单一真源与总表**：`data/master.json`、`data/catalog_all.csv`、`data/steam_games.md`
- **金山文档同步就绪 TSV**：`data/kdocs_incremental_v3.tsv`（配合 `docs/09-金山文档表格重构方案.md` 使用）
- **标准化“玩法优先”原始资料包**：`briefs/<appid>.md`（73 份，含清洗后商店简介 + 分层带时长好评/差评原文）

## 工作流文档（docs/）

- `docs/01-项目背景与决策记录.md`：历史演进与被推翻过的判断
- `docs/02-分类标准.md`：挂机放置 / 增量 / 桌面伴侣判定标准
- `docs/03-文章写作规则.md`、`docs/04-生产流程.md`、`docs/05-经验与失败案例.md`：早期版本规范与踩坑复盘
- **`docs/06-定调卡模板-v3.md`**：S（280–400）/ A（180–280）/ B（100–170）三档定调卡
- **`docs/07-小黑盒撰稿提示词-v3.md`**：小黑盒口吻 + 白描克制 + 作者亲改三档标杆范文
- **`docs/08-毒舌审校提示词-v3.md`**：独立上下文六条硬红线质检
- **`docs/09-金山文档表格重构方案.md`**：公开主表 16 列方案与安全写回流程

## 一键刷新流水线（tools/v2/）

```bash
python tools/v2/build_candidates.py
python tools/v2/fetch_steam_master.py
python tools/v2/fetch_reviews_stratified.py
python tools/v2/validate_master.py
python tools/v2/build_tracks_and_briefs.py
```

## 本次 v3.0 重构修复的关键历史缺陷

1. **去重与拦截试玩版**：修复旧表将 `Progress98 Demo (5268750)` 与 `CompactO Demo (1678180)` 错录成重复行的问题，拦截序章 `Lhama Clicker Prologue (2399310)`。
2. **修复简中/全语言口径混排**：改用 `appreviewhistogram` 官方全语言精确数据排序，救回被简中口径误杀的 `AdVenture Capitalist (86.7%)`、`Revolution Idle (86.3%)`、`Tap Ninja (85.2%)`，并对简中低于全语言 ≥10% 的 7 款游戏自动打标 `⚠️`。
3. **补齐 2024–2025 缺失头部作品**：新增 25 款（含 `Nodebuster`、`Digseum`、`Magic Research 2`、`Unnamed Space Idle`、`Keep on Mining!` 初代、`A Game About Feeding A Black Hole`、`Magic Archery`、`Rusty's Retirement`、`Ropuka's Idle Island` 等）。
4. **修复评论抓取截断 Bug**：用 `HTMLParser` 剥离嵌套 Steam 徽章，根治旧库 `Kittens Game` / `Antimatter Dimensions` 等 8 款 0 评论或占位符污染问题。
