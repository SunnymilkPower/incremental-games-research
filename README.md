# 增量游戏社区资料库与小黑盒推荐工作流（v3.0 重构版）

面向 Steam 增量游戏（Incremental / Idle）的自动化资料库与小黑盒文章生产体系。v3.0 完成全量数据重构：改用 Steam 官方 JSON 双口径抓取（全语言 + 简中）、10 好评 + 8 差评分层采样、SteamDB Rating 贝叶斯排序、补齐 2024–2025 缺失头部作品，并建立独立撰稿 + 毒舌审校六红线闭环。

## 核心入口

- **分赛道榜单与四篇小黑盒专题规划**：`data/tracks_summary.md`（按长线多层转生 / 短篇主动爽游 / 桌面常驻伴侣 / 冷门观察池 清晰分轨）
- **硬门禁质检报告**：`data/validation_report.md`（119 款候选池：0 重复、0 错配、0 评论样本告警）
- **单一真源与总表**：`data/master.json`（119 款）、`data/catalog_all.csv`、`data/main_table_v3.tsv`、`data/tracks_summary.md`
- **金山文档同步就绪 TSV**：`data/kdocs_incremental_v3.tsv`（配合 `docs/09-金山文档表格重构方案.md` 使用）
- **标准化“玩法优先”原始资料包**：`briefs/<appid>.md`（81 份，含清洗后商店简介 + 分层带时长好评/差评原文）

## 工作流文档（docs/）

- `docs/01-项目背景与决策记录.md`：历史演进与被推翻过的判断
- `docs/02-分类标准.md`：挂机放置 / 增量 / 桌面伴侣判定标准
- `docs/03-文章写作规则.md`、`docs/04-生产流程.md`、`docs/05-经验与失败案例.md`：早期版本规范与踩坑复盘
- **`docs/06-定调卡模板-v3.md`**：S（280–420）/ A（200–320）/ B（100–180）三档定调卡
- **`docs/07-小黑盒撰稿提示词-v3.md`**：小黑盒口吻 + 白描克制 + 作者亲改三档标杆范文
- **`docs/08-毒舌审校提示词-v3.md`**：独立上下文六条硬红线质检
- **`docs/09-金山文档表格重构方案.md`**：公开主表 16 列方案与安全写回流程

## 统一入口 `tools/iwf.py`（唯一维护入口，2026-12 起）

路径全部集中在 `tools/iwf.config.json`；旧脚本（`tools/v2/`、`../workflow-v2/scripts/`）保留为历史归档，不再直接改。

```bash
python tools/iwf.py status                 # 看板：master/成稿/评论/主表/分赛道计数与漂移
python tools/iwf.py doctor                 # 硬门禁：0 HARD 才可继续；WARN 只提示
python tools/iwf.py ingest --dry-run       # 先预演待合并的 extra master（含评论样本核对）
python tools/iwf.py ingest --plan <appid→赛道>.json   # 正式并入（写 master/tracks/reviews/merge_log）
python tools/iwf.py fetch --part all       # 联网刷新 Steam 元数据 + 分层评论（走 tools/v3，需配置代理）
python tools/iwf.py fetch --part annotate  # 只补 release 口径字段（released/early_access/coming_soon）
python tools/iwf.py fetch --part reviews --appids 5019170,4729050   # 只抓指定款的分层评论（默认取写名单）
python tools/iwf.py tracks --assign <appid→赛道>.json   # 把已收录 AppID 归入赛道（幂等，写 merge_log）
python tools/iwf.py build                  # 重建 main_table_v3 / tracks_summary / briefs
python tools/iwf.py lint "F:/增量游戏文章/v3-成稿"   # 批量跑 v3_lint 并汇总条目 PASS/FAIL
python tools/iwf.py draft <v3文章.md>      # 编译本地预览与只存草稿脚本
python tools/iwf.py sync-kdocs --sheet "增量精选_v3" --preset-29 --filter   # 写入新工作表（推荐先试写）
python tools/iwf.py sync-kdocs --sheet "主表" --allow-protected --preset-29 --filter   # 原地更新受保护主表

> 同步依赖 `iwf.config.json` 的 `kdocs.script`（v3_sync_kdocs.py）与 `kdocs.external_client_dir`（内含 `wps.py` + `wps_token.json`）。`iwf` 会把 `WPS_TOKEN` 环境变量指向该目录的 token；token 过期时在依赖目录跑 `python wps.py auth` 重新授权。
```

### fetch 底层（2026-12 起改为 v3.3 三件套）

- `tools/v3/steam_master.py`：appdetails 官方 JSON + appreviewhistogram 精确计数 + 商店页 HTML（年龄门禁 Cookie），补 SteamDB Rating / Wilson 下界 / 简中双口径 / AI 披露 / 抢先体验 / 个人资料受限 / 标签。
- `tools/v3/reviews_stratified.py`：HTMLParser 剥离嵌套徽章，10 好评 + 8 差评，简中优先英文回退，样本时长中位数，断点续跑。
- 端口/并发在 `tools/iwf.config.json` 的 `network.proxy` / `fetch_workers` / `reviews_pos` / `reviews_neg`；抓取前自动备份 master 到 `data/backups/`。
- master 新增口径字段：`release_state`（released / early_access / coming_soon）、`first_steam_release`、`ea_since`（抢先体验上线日）、`release_year_source`。`release_year` 保持 Steam 发售日原值，EA 游戏不把 EA 上线日伪装成正式首发。

doctor 红线：主键重复 / URL 错配 / 抓取失败 / 缺字段 / 成稿已写但真源漏登记 / tracks 幽灵 AppID / ≥80% 且 ≥100 评未分池 / 主表有数但 master 未收录。
doctor 软告警（v3_validate 合并）：release 口径缺失、评论 0 好评或总差评 ≥30 却 0 差评、≥80% 但 <100 评未入观察池、旧库 below80 救回。

## 本次 v3.0 重构修复的关键历史缺陷

1. **去重与拦截试玩版**：修复旧表将 `Progress98 Demo (5268750)` 与 `CompactO Demo (1678180)` 错录成重复行的问题，拦截序章 `Lhama Clicker Prologue (2399310)`。
2. **修复简中/全语言口径混排**：改用 `appreviewhistogram` 官方全语言精确数据排序，救回被简中口径误杀的 `AdVenture Capitalist (86.7%)`、`Revolution Idle (86.3%)`、`Tap Ninja (85.2%)`，并对简中低于全语言 ≥10% 的 7 款游戏自动打标 `⚠️`。
3. **补齐 2024–2025 缺失头部作品**：新增 25 款（含 `Nodebuster`、`Digseum`、`Magic Research 2`、`Unnamed Space Idle`、`Keep on Mining!` 初代、`A Game About Feeding A Black Hole`、`Magic Archery`、`Rusty's Retirement`、`Ropuka's Idle Island` 等）。
4. **修复评论抓取截断 Bug**：用 `HTMLParser` 剥离嵌套 Steam 徽章，根治旧库 `Kittens Game` / `Antimatter Dimensions` 等 8 款 0 评论或占位符污染问题。
