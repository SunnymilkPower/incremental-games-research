# 重构后增量游戏分赛道总览与小黑盒专题规划

排序统一采用 **SteamDB Rating（贝叶斯平滑评分）**，彻底解决“11 篇 100% 霸榜”和“简中/全语言口径混排”两大历史缺陷。

## 赛道一：长线多层转生与策略深度增量（评测 ≥100）（68 款）

以多层转生、自动化构筑、几十至上千小时长线数值推进为核心的经典与硬核增量游戏。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1454400 | [Cookie Clicker](https://store.steampowered.com/app/1454400/) | 94.71 | 96.2% (97,546) | 95%(3931) | ¥22 | ✓ | 2021 | 原库 | 10/8 |
| 2 | 1754720 | [英雄黄昏-文字三国志&曹贼模拟器](https://store.steampowered.com/app/1754720/) | 93.83 | 97.7% (4,246) | 97%(3336) | 免费 | ✓ | 2021 | 原库 | 10/8 |
| 3 | 1147690 | [NGU IDLE](https://store.steampowered.com/app/1147690/) | 92.81 | 95.4% (13,973) | 92%(276) | 免费 | ✗ | 2019 | 原库 | 10/8 |
| 4 | 1970460 | [Garden Galaxy](https://store.steampowered.com/app/1970460/) | 92.75 | 97.2% (2,609) | 98%(704) | ¥42 | ✗ | 2022 | 原库 | 10/8 |
| 5 | 1468260 | [Leaf Blower Revolution - Idle Game](https://store.steampowered.com/app/1468260/) | 91.97 | 94.0% (29,280) | 91%(250) | 免费 | ✗ | 2020 | 原库 | 10/8 |
| 6 | 3483740 | [Cast n Chill](https://store.steampowered.com/app/3483740/) | 91.73 | 94.6% (8,953) | 87%(923) | ¥58 | ✓ | 2025 | 原库 | 10/8 |
| 7 | 1535560 | [Farmer Against Potatoes Idle](https://store.steampowered.com/app/1535560/) | 91.64 | 94.5% (8,666) | 92%(667) | 免费 | ✓ | 2024 | 原库 | 10/8 |
| 8 | 1473350 | [糯米团子历代记](https://store.steampowered.com/app/1473350/) | 91.62 | 94.4% (9,966) | 90%(829) | ¥28 | ✓ | 2023 | 原库 | 10/8 |
| 9 | 1812820 | [Bitburner](https://store.steampowered.com/app/1812820/) | 91.52 | 94.5% (8,223) | - | 免费 | ✗ | 2021 | 补齐 | 10/8 |
| 10 | 3218350 | [Melvor Idle 2: A RuneScape Adventure](https://store.steampowered.com/app/3218350/) | 90.83 | 94.8% (3,088) | 86%(352) | ¥58 | ✗ | 2026 | 原库 | 10/8 |
| 11 | 946050 | [Soda Dungeon 2](https://store.steampowered.com/app/946050/) | 90.75 | 93.9% (6,254) | 95%(649) | 免费 | ✓ | 2020 | 原库 | 10/8 |
| 12 | 893850 | [漫长等待](https://store.steampowered.com/app/893850/) | 89.33 | 92.2% (7,445) | 89%(656) | ¥58 | ✓ | 2020 | 原库 | 10/8 |
| 13 | 1980530 | [Kiwi Clicker - Juiced Up](https://store.steampowered.com/app/1980530/) | 88.85 | 93.4% (1,777) | - | ¥22 | ✓ | 2022 | 原库 | 10/8 |
| 14 | 2276930 | [Chillquarium](https://store.steampowered.com/app/2276930/) | 88.75 | 91.5% (8,299) | 85%(1142) | ¥26 | ✓ | 2023 | 原库 | 10/8 |
| 15 | 2471100 | [Unnamed Space Idle](https://store.steampowered.com/app/2471100/) | 88.6 | 91.8% (4,956) | 92%(588) | 免费 | ✓ | 2023 | 补齐 | 10/8 |
| 16 | 3606890 | [Upload Labs](https://store.steampowered.com/app/3606890/) | 88.55 | 91.2% (9,409) | 90%(201) | 免费 | ✗ | 2025 | 补齐 | 10/8 |
| 17 | 1399720 | [Antimatter Dimensions](https://store.steampowered.com/app/1399720/) | 88.41 | 91.6% (5,028) | 96%(244) | 免费 | ✗ | 2022 | 原库 | 10/8 |
| 18 | 1960270 | [Lootun](https://store.steampowered.com/app/1960270/) | 87.98 | 93.2% (1,095) | - | ¥24 | ✗ | 2024 | 原库 | 10/8 |
| 19 | 363970 | [Clicker Heroes](https://store.steampowered.com/app/363970/) | 87.96 | 89.3% (68,034) | 90%(6225) | 免费 | ✓ | 2015 | 原库 | 10/8 |
| 20 | 977400 | [Cell to Singularity - Evolution Never Ends](https://store.steampowered.com/app/977400/) | 87.55 | 89.3% (31,516) | 89%(4603) | 免费 | ✓ | 2021 | 原库 | 10/8 |
| 21 | 3788420 | [Scratch Inc.](https://store.steampowered.com/app/3788420/) | 87.08 | 91.0% (2,414) | - | 免费 | ✓ | 2025 | 原库 | 10/8 |
| 22 | 1267910 | [Melvor Idle 梅尔沃放置](https://store.steampowered.com/app/1267910/) | 86.93 | 89.1% (15,729) | 84%(3340) | ¥42 | ✓ | 2021 | 原库 | 10/8 |
| 23 | 3136330 | [Tiny Terraces](https://store.steampowered.com/app/3136330/) | 86.84 | 92.0% (1,062) | - | ¥25 | ✓ | 2025 | 原库 | 10/8 |
| 24 | 2864890 | [Magic Research 2](https://store.steampowered.com/app/2864890/) | 86.7 | 92.9% (630) | - | ¥26 | ✗ | 2024 | 补齐 | 10/8 |
| 25 | 2494810 | [漆黑猎场](https://store.steampowered.com/app/2494810/) | 86.23 | 91.8% (805) | - | ¥38 | ✓ | 2025 | 原库 | 10/8 |
| 26 | 3861280 | [挂机手游模拟器](https://store.steampowered.com/app/3861280/) | 86.19 | 91.1% (1,158) | - | ¥12 | ✓ | 2025 | 原库 | 10/8 |
| 27 | 1863750 | [挂机神话](https://store.steampowered.com/app/1863750/) | 86.03 | 90.3% (1,786) | - | ¥9 | ✓ | 2023 | 原库 | 10/8 |
| 28 | 1877960 | [Trimps](https://store.steampowered.com/app/1877960/) | 85.89 | 90.2% (1,619) | - | 免费 | ✗ | 2022 | 补齐 | 10/8 |
| 29 | 2207490 | [工业小镇：放置版](https://store.steampowered.com/app/2207490/) | 85.66 | 90.3% (1,292) | - | ¥22 | ✓ | 2024 | 原库 | 10/8 |
| 30 | 5457010 | [777勇者 ～逆时之人～](https://store.steampowered.com/app/5457010/) | 85.55 | 93.8% (257) | - | ¥22 | ✓ | 2026 | 原库 | 10/0 |
| 31 | 758190 | [龙崖](https://store.steampowered.com/app/758190/) | 85.42 | 88.0% (8,007) | 89%(5688) | ¥35 | ✓ | 2018 | 原库 | 10/8 |
| 32 | 346900 | [AdVenture Capitalist](https://store.steampowered.com/app/346900/) | 85.37 | 86.7% (68,192) | 78%(651) | 免费 | ✗ | 2015 | 救回 | 10/8 |
| 33 | 3035500 | [架空地图模拟器](https://store.steampowered.com/app/3035500/) | 84.98 | 88.0% (4,561) | 91%(1960) | ¥27 | ✓ | 2024 | 原库 | 10/8 |
| 34 | 3471800 | [Vanguard Galaxy](https://store.steampowered.com/app/3471800/) | 84.92 | 90.8% (638) | - | ¥36 | ✗ | 2025 | 原库 | 10/8 |
| 35 | 610080 | [Realm Grinder](https://store.steampowered.com/app/610080/) | 84.27 | 86.7% (8,079) | 86%(361) | 免费 | ✗ | 2017 | 原库 | 10/8 |
| 36 | 2763740 | [Revolution Idle](https://store.steampowered.com/app/2763740/) | 84.23 | 86.3% (13,869) | 68%(486) ⚠️ | 免费 | ✓ | 2025 | 救回 | 10/8 |
| 37 | 1011510 | [Wizard And Minion Idle](https://store.steampowered.com/app/1011510/) | 84.22 | 89.3% (881) | - | 免费 | ✗ | 2019 | 原库 | 10/8 |
| 38 | 1097410 | [Kittens Game](https://store.steampowered.com/app/1097410/) | 83.99 | 95.1% (103) | - | ¥33 | ✓ | 2026 | 原库 | 10/4 |
| 39 | 3936270 | [不管了先把游戏做完上线 / It's Fine](https://store.steampowered.com/app/3936270/) | 83.81 | 89.2% (715) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 40 | 2628420 | [Croakoloco](https://store.steampowered.com/app/2628420/) | 83.55 | 89.7% (486) | - | ¥26 | ✓ | 2024 | 原库 | 10/8 |
| 41 | 2942780 | [Bloobs Adventure Idle](https://store.steampowered.com/app/2942780/) | 83.5 | 88.6% (810) | - | ¥33 | ✗ | 2026 | 原库 | 10/8 |
| 42 | 3472890 | [欢乐水族馆](https://store.steampowered.com/app/3472890/) | 83.4 | 89.3% (550) | - | ¥26 | ✓ | 2025 | 原库 | 10/8 |
| 43 | 1891700 | [Tap Ninja - Idle game](https://store.steampowered.com/app/1891700/) | 83.08 | 85.2% (11,289) | 75%(820) ⚠️ | 免费 | ✓ | 2022 | 救回 | 10/8 |
| 44 | 2311680 | [Magic Research](https://store.steampowered.com/app/2311680/) | 82.97 | 89.3% (430) | - | ¥22 | ✗ | 2023 | 原库 | 10/8 |
| 45 | 1197260 | [The Perfect Tower II](https://store.steampowered.com/app/1197260/) | 82.78 | 85.6% (4,817) | - | 免费 | ✗ | 2025 | 原库 | 10/8 |
| 46 | 2712380 | [Legends of Dragaea: Idle Dungeons](https://store.steampowered.com/app/2712380/) | 82.07 | 86.6% (1,037) | - | ¥44.99 | ✓ | 2025 | 原库 | 10/8 |
| 47 | 992070 | [Idle Wizard](https://store.steampowered.com/app/992070/) | 82.06 | 85.7% (2,023) | - | 免费 | ✓ | 2019 | 原库 | 10/8 |
| 48 | 612020 | [Zombidle : REMONSTERED](https://store.steampowered.com/app/612020/) | 81.82 | 85.4% (1,989) | - | 免费 | ✓ | 2017 | 原库 | 10/8 |
| 49 | 466170 | [Idling to Rule the Gods](https://store.steampowered.com/app/466170/) | 80.79 | 84.1% (2,320) | - | 免费 | ✗ | 2016 | 原库 | 10/8 |
| 50 | 4992770 | [无限轮回：增量](https://store.steampowered.com/app/4992770/) | 80.73 | 90.2% (122) | - | ¥18 | ✓ | 2026 | 原库 | 10/8 |
| 51 | 5160800 | [Find The Needle](https://store.steampowered.com/app/5160800/) | 80.66 | 84.6% (1,387) | - | ¥54 | ✓ | 2026 | 原库 | 10/8 |
| 52 | 1482860 | [Idle Research](https://store.steampowered.com/app/1482860/) | 80.34 | 83.7% (2,094) | - | 免费 | ✗ | 2022 | 原库 | 10/8 |
| 53 | 1593350 | [Increlution](https://store.steampowered.com/app/1593350/) | 80.34 | 84.3% (1,282) | - | ¥18 | ✗ | 2021 | 原库 | 10/8 |
| 54 | 1910680 | [Orb of Creation](https://store.steampowered.com/app/1910680/) | 80.33 | 83.6% (2,361) | - | ¥48 | ✗ | 2026 | 原库 | 10/8 |
| 55 | 3959050 | [归途海龟](https://store.steampowered.com/app/3959050/) | 80.0 | 86.7% (279) | - | ¥20 | ✓ | 2025 | 原库 | 10/8 |
| 56 | 4573090 | [米粒新世界](https://store.steampowered.com/app/4573090/) | 79.88 | 85.6% (443) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 57 | 1814010 | [Stuck In Time](https://store.steampowered.com/app/1814010/) | 79.62 | 83.8% (1,065) | - | ¥32 | ✗ | 2021 | 原库 | 10/8 |
| 58 | 4613890 | [Lazy Kickers](https://store.steampowered.com/app/4613890/) | 79.28 | 89.0% (100) | - | ¥15 | ✗ | 2026 | 原库 | 10/8 |
| 59 | 1353300 | [闲置猎手](https://store.steampowered.com/app/1353300/) | 78.96 | 80.7% (13,564) | 60%(445) ⚠️ | 免费 | ✓ | 2020 | 补齐 | 10/8 |
| 60 | 2897580 | [放置英雄TD:塔防RPG (Idle Hero TD)](https://store.steampowered.com/app/2897580/) | 78.93 | 82.5% (1,585) | - | 免费 | ✓ | 2024 | 原库 | 10/8 |
| 61 | 4343400 | [挂机修仙](https://store.steampowered.com/app/4343400/) | 78.87 | 86.7% (166) | - | ¥9 | ✓ | 2026 | 原库 | 9/8 |
| 62 | 4078200 | [矮人吞山](https://store.steampowered.com/app/4078200/) | 78.82 | 82.4% (1,468) | - | ¥36 | ✓ | 2026 | 原库 | 10/8 |
| 63 | 4009730 | [Feed the Reactor](https://store.steampowered.com/app/4009730/) | 78.16 | 82.7% (705) | - | ¥29 | ✗ | 2026 | 原库 | 10/8 |
| 64 | 5304530 | [AUTOMATE DEATH](https://store.steampowered.com/app/5304530/) | 77.78 | 86.8% (106) | - | ¥21.71 | ✓ | 2026 | 原库 | 10/7 |
| 65 | 1546320 | [Your Chronicle](https://store.steampowered.com/app/1546320/) | 77.68 | 80.4% (3,187) | 67%(332) ⚠️ | 免费 | ✓ | 2021 | 补齐 | 10/8 |
| 66 | 2843640 | [奇果工坊 (Idle Colony)](https://store.steampowered.com/app/2843640/) | 77.26 | 82.0% (577) | - | ¥26 | ✓ | 2024 | 补齐 | 10/8 |
| 67 | 3298520 | [Idle Iktah](https://store.steampowered.com/app/3298520/) | 76.01 | 81.2% (388) | - | 免费 | ✓ | 2026 | 原库 | 10/8 |
| 68 | 2238180 | [Idle Dice 2](https://store.steampowered.com/app/2238180/) | 75.73 | 81.0% (358) | - | 免费 | ✗ | 2023 | 原库 | 10/8 |

## 赛道二：短篇主动爽游 / Nodebuster 式增量（评测 ≥100）（55 款）

2–10 小时有明确结局、靠技能树和主动操作提供高密度正反馈的现代短篇增量游戏。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3862670 | [龟龟潜海记 Shelldiver](https://store.steampowered.com/app/3862670/) | 96.17 | 98.7% (18,475) | 98%(6592) | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 2 | 2905170 | [Magic Archery](https://store.steampowered.com/app/2905170/) | 95.16 | 98.3% (8,826) | - | 免费 | ✗ | 2024 | 补齐 | 10/8 |
| 3 | 3370870 | [Berry Bury Berry](https://store.steampowered.com/app/3370870/) | 94.96 | 98.0% (9,993) | - | ¥33 | ✓ | 2026 | 原库 | 10/8 |
| 4 | 3107330 | [Nodebuster](https://store.steampowered.com/app/3107330/) | 94.59 | 97.2% (14,320) | - | ¥15 | ✗ | 2024 | 补齐 | 10/8 |
| 5 | 3361470 | [Digseum](https://store.steampowered.com/app/3361470/) | 94.38 | 97.5% (8,296) | - | ¥15 | ✗ | 2024 | 补齐 | 10/8 |
| 6 | 5133900 | [Can 'Em All](https://store.steampowered.com/app/5133900/) | 93.92 | 97.6% (5,095) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 7 | 5279840 | [哐哐拆 （SCRAPSCRAP）](https://store.steampowered.com/app/5279840/) | 93.85 | 97.4% (5,688) | 96%(412) | ¥28 | ✓ | 2026 | 原库 | 10/8 |
| 8 | 4984870 | [Selkie's Salvage&Co.](https://store.steampowered.com/app/4984870/) | 93.72 | 98.9% (1,731) | - | ¥26 | ✗ | 2026 | 原库 | 10/8 |
| 9 | 5037510 | [Playrooms](https://store.steampowered.com/app/5037510/) | 93.6 | 97.8% (3,201) | - | ¥29 | ✗ | 2026 | 原库 | 10/8 |
| 10 | 3372980 | [摩天法师塔 Tower Wizard](https://store.steampowered.com/app/3372980/) | 93.55 | 96.5% (9,438) | - | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 11 | 5472080 | [SHRED A BILLION](https://store.steampowered.com/app/5472080/) | 93.28 | 96.7% (6,090) | 96%(395) | ¥25 | ✓ | 2026 | 原库 | 10/8 |
| 12 | 2186320 | [冲突时代：世界大战模拟器](https://store.steampowered.com/app/2186320/) | 93.0 | 95.8% (10,252) | - | ¥27 | ✓ | 2023 | 原库 | 10/8 |
| 13 | 3981100 | [Leaf it Alone](https://store.steampowered.com/app/3981100/) | 92.23 | 95.1% (9,509) | 84%(412) ⚠️ | ¥26 | ✓ | 2025 | 原库 | 10/8 |
| 14 | 3946950 | [Click the Button](https://store.steampowered.com/app/3946950/) | 90.94 | 94.1% (6,167) | - | ¥15 | ✓ | 2026 | 原库 | 10/8 |
| 15 | 3769130 | [Keep on Mining!](https://store.steampowered.com/app/3769130/) | 90.43 | 93.3% (8,607) | 78%(318) ⚠️ | ¥22 | ✓ | 2025 | 补齐 | 10/8 |
| 16 | 4304900 | [ 考古致富:挖出个博物馆](https://store.steampowered.com/app/4304900/) | 90.1 | 95.6% (1,101) | - | ¥29.99 | ✓ | 2026 | 原库 | 10/8 |
| 17 | 4390080 | [Bottled by Bears](https://store.steampowered.com/app/4390080/) | 89.82 | 98.4% (312) | - | ¥32 | ✓ | 2026 | 原库 | 10/3 |
| 18 | 4312190 | [破壳行动 (CRACK)](https://store.steampowered.com/app/4312190/) | 89.2 | 92.6% (4,231) | - | ¥29.90 | ✓ | 2026 | 原库 | 10/8 |
| 19 | 5345040 | [Stick A Fork](https://store.steampowered.com/app/5345040/) | 88.9 | 97.8% (268) | - | ¥22 | ✓ | 2026 | 原库 | 10/2 |
| 20 | 1988550 | [To The Core](https://store.steampowered.com/app/1988550/) | 88.89 | 92.1% (5,234) | - | ¥33 | ✗ | 2023 | 补齐 | 10/8 |
| 21 | 1091920 | [Plantera 2: Golden Acorn](https://store.steampowered.com/app/1091920/) | 88.58 | 93.7% (1,264) | - | ¥22 | ✓ | 2023 | 原库 | 10/8 |
| 22 | 2718240 | [小松林 PolyPine](https://store.steampowered.com/app/2718240/) | 88.26 | 95.8% (403) | - | ¥36 | ✓ | 2025 | 原库 | 10/8 |
| 23 | 3972320 | [Loot Loop](https://store.steampowered.com/app/3972320/) | 88.17 | 92.4% (2,073) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 24 | 5019170 | [桌面杀虫](https://store.steampowered.com/app/5019170/) | 87.89 | 98.7% (149) | - | ¥22 | ✓ | 2026 | 原库 | 10/2 |
| 25 | 2619650 | [魔釜小女巫](https://store.steampowered.com/app/2619650/) | 87.88 | 92.3% (1,774) | - | ¥58 | ✓ | 2025 | 补齐 | 10/8 |
| 26 | 5258340 | [One Million Coins](https://store.steampowered.com/app/5258340/) | 87.86 | 91.9% (2,433) | - | ¥10.83 | ✓ | 2026 | 原库 | 10/8 |
| 27 | 616110 | [SPACEPLAN](https://store.steampowered.com/app/616110/) | 87.43 | 90.9% (3,546) | 93%(433) | ¥15 | ✓ | 2017 | 补齐 | 10/8 |
| 28 | 2237970 | [浮岛新世界](https://store.steampowered.com/app/2237970/) | 87.24 | 90.8% (3,158) | - | ¥58 | ✓ | 2023 | 原库 | 10/8 |
| 29 | 3503440 | [咖啡星矿工 Astro Prospector](https://store.steampowered.com/app/3503440/) | 87.0 | 90.5% (3,383) | 77%(672) ⚠️ | ¥25 | ✓ | 2025 | 补齐 | 10/8 |
| 30 | 4090270 | [BastionOS](https://store.steampowered.com/app/4090270/) | 86.91 | 96.7% (180) | - | ¥14.89 | ✓ | 2026 | 原库 | 10/5 |
| 31 | 3244220 | [掘地求财](https://store.steampowered.com/app/3244220/) | 86.76 | 88.7% (19,757) | 72%(406) ⚠️ | ¥18.50 | ✓ | 2025 | 原库 | 10/8 |
| 32 | 4323290 | [Flippant](https://store.steampowered.com/app/4323290/) | 86.73 | 95.6% (228) | - | ¥15 | ✗ | 2026 | 原库 | 10/7 |
| 33 | 3694480 | [A Game About Feeding A Black Hole](https://store.steampowered.com/app/3694480/) | 85.32 | 88.5% (3,924) | 78%(259) ⚠️ | ¥29 | ✓ | 2025 | 补齐 | 10/8 |
| 34 | 5152560 | [Quadrillion Carrots](https://store.steampowered.com/app/5152560/) | 85.19 | 89.3% (1,780) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 35 | 4271160 | [Zero Stress King: Idle Defense](https://store.steampowered.com/app/4271160/) | 85.02 | 88.8% (2,278) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 36 | 5455340 | [Punch The Walls](https://store.steampowered.com/app/5455340/) | 84.18 | 89.1% (965) | - | ¥13 | ✓ | 2026 | 原库 | 10/8 |
| 37 | 3925760 | [Unfair Flips](https://store.steampowered.com/app/3925760/) | 83.94 | 87.4% (2,839) | - | ¥11 | ✗ | 2025 | 补齐 | 10/8 |
| 38 | 4526450 | [Incremental RTS](https://store.steampowered.com/app/4526450/) | 83.76 | 93.3% (150) | - | ¥21.27 | ✗ | 2026 | 原库 | 9/8 |
| 39 | 4869280 | [Defender of Darkness](https://store.steampowered.com/app/4869280/) | 83.55 | 94.0% (117) | - | ¥33 | ✓ | 2026 | 原库 | 10/1 |
| 40 | 4594150 | [长官，兽人大军冲上来了](https://store.steampowered.com/app/4594150/) | 83.49 | 86.2% (5,383) | - | ¥34 | ✓ | 2026 | 原库 | 10/8 |
| 41 | 3767740 | [Outhold](https://store.steampowered.com/app/3767740/) | 83.32 | 87.0% (2,159) | - | ¥24.99 | ✓ | 2025 | 补齐 | 10/8 |
| 42 | 4832970 | [What the Buck?!](https://store.steampowered.com/app/4832970/) | 82.92 | 88.8% (519) | - | ¥28 | ✓ | 2026 | 原库 | 10/8 |
| 43 | 4536900 | [无尽王权](https://store.steampowered.com/app/4536900/) | 82.39 | 90.6% (202) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 44 | 3950770 | [More Sushi!](https://store.steampowered.com/app/3950770/) | 80.11 | 87.6% (210) | - | ¥15 | ✗ | 2025 | 原库 | 10/8 |
| 45 | 4149040 | [大钻头矿业无限公司](https://store.steampowered.com/app/4149040/) | 79.84 | 86.5% (288) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 46 | 3359200 | [All Aboard! 火车防御特快](https://store.steampowered.com/app/3359200/) | 79.13 | 84.9% (391) | - | ¥19 | ✓ | 2025 | 原库 | 10/8 |
| 47 | 4448490 | [Planet Harvester: Incremental Odyssey](https://store.steampowered.com/app/4448490/) | 78.78 | 87.8% (115) | - | ¥26 | ✓ | 2026 | 原库 | 10/6 |
| 48 | 4353350 | [Meeple Incremental](https://store.steampowered.com/app/4353350/) | 78.22 | 86.9% (122) | - | ¥26 | ✓ | 2026 | 原库 | 10/8 |
| 49 | 3593780 | [Lumberjacked](https://store.steampowered.com/app/3593780/) | 77.33 | 81.8% (681) | - | ¥22 | ✗ | 2025 | 补齐 | 10/8 |
| 50 | 5340870 | [Underbloom](https://store.steampowered.com/app/5340870/) | 77.15 | 84.7% (157) | - | ¥15 | ✓ | 2026 | 原库 | 10/8 |
| 51 | 4286550 | [Keep on Mining! - Worlds](https://store.steampowered.com/app/4286550/) | 77.1 | 80.1% (2,164) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 52 | 4026250 | [Project P.I.T.T.](https://store.steampowered.com/app/4026250/) | 76.97 | 80.4% (1,427) | - | ¥36 | ✓ | 2026 | 原库 | 10/8 |
| 53 | 4456110 | [天体回收公司](https://store.steampowered.com/app/4456110/) | 76.11 | 83.7% (141) | - | ¥24 | ✓ | 2026 | 原库 | 10/8 |
| 54 | 4224500 | [Pupple Pop](https://store.steampowered.com/app/4224500/) | 75.21 | 82.8% (128) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 55 | 4415120 | [万物皆可嗦](https://store.steampowered.com/app/4415120/) | 75.18 | 82.0% (167) | - | ¥20 | ✓ | 2026 | 原库 | 10/8 |

## 赛道三：可玩的桌面常驻伴侣 / 摸鱼挂件（评测 ≥100）（54 款）

贴在屏幕边角常驻、不打扰日常工作且具备可玩循环的桌面伴侣类游戏（非纯桌宠）。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1920960 | [虚拟桌宠模拟器](https://store.steampowered.com/app/1920960/) | 96.33 | 98.1% (57,447) | 98%(44064) | 免费 | ✓ | 2023 | 原库 | 10/8 |
| 2 | 3548580 | [放松时光：与你共享Lo-Fi故事](https://store.steampowered.com/app/3548580/) | 95.7 | 98.4% (14,412) | 98%(9636) | ¥39 | ✓ | 2025 | 原库 | 10/8 |
| 3 | 1369320 | [Virtual Cottage](https://store.steampowered.com/app/1369320/) | 94.74 | 97.5% (12,367) | 98%(1509) | 免费 | ✗ | 2020 | 原库 | 10/8 |
| 4 | 2113850 | [Spirit City: Lofi Sessions](https://store.steampowered.com/app/2113850/) | 94.73 | 97.3% (16,428) | 95%(2499) | ¥40 | ✓ | 2024 | 原库 | 10/8 |
| 5 | 2666510 | [Rusty's Retirement](https://store.steampowered.com/app/2666510/) | 93.81 | 96.4% (14,498) | 95%(3626) | ¥29 | ✓ | 2024 | 补齐 | 10/8 |
| 6 | 3454590 | [Cornerpond](https://store.steampowered.com/app/3454590/) | 92.39 | 96.7% (2,689) | 97%(214) | ¥15 | ✗ | 2025 | 原库 | 10/8 |
| 7 | 3416070 | [青蛙的空之绿洲](https://store.steampowered.com/app/3416070/) | 91.52 | 95.2% (4,263) | 94%(489) | ¥15 | ✓ | 2025 | 补齐 | 10/8 |
| 8 | 3399960 | [悠哉钓鱼](https://store.steampowered.com/app/3399960/) | 91.5 | 95.7% (2,806) | 95%(1235) | ¥26 | ✓ | 2025 | 原库 | 10/8 |
| 9 | 2826180 | [Chill Pulse 心流小筑](https://store.steampowered.com/app/2826180/) | 91.49 | 95.0% (4,926) | 95%(3011) | ¥22 | ✓ | 2024 | 原库 | 10/8 |
| 10 | 2581950 | [全球鱼友俱乐部：放置好时光](https://store.steampowered.com/app/2581950/) | 91.25 | 95.1% (3,666) | 84%(246) ⚠️ | ¥30.94 | ✓ | 2025 | 原库 | 10/8 |
| 11 | 3673060 | [如何训练你的鸡](https://store.steampowered.com/app/3673060/) | 90.41 | 94.9% (2,127) | - | ¥10.99 | ✓ | 2025 | 原库 | 10/8 |
| 12 | 3404470 | [线条小狗：动物温泉](https://store.steampowered.com/app/3404470/) | 90.14 | 94.1% (3,014) | 93%(1496) | ¥26 | ✓ | 2025 | 原库 | 10/8 |
| 13 | 4270850 | [SCREENSIDE FISHER](https://store.steampowered.com/app/4270850/) | 90.13 | 98.3% (361) | - | 免费 | ✓ | 2026 | 原库 | 10/4 |
| 14 | 3314340 | [Burgie's Cozy Kitchen](https://store.steampowered.com/app/3314340/) | 90.07 | 94.8% (1,794) | - | ¥27.90 | ✓ | 2025 | 原库 | 10/8 |
| 15 | 3167550 | [动物栏：桌面牧场](https://store.steampowered.com/app/3167550/) | 88.99 | 91.9% (7,403) | 91%(4575) | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 16 | 3167540 | [遗忘週一咖啡馆](https://store.steampowered.com/app/3167540/) | 88.12 | 94.7% (583) | - | ¥36 | ✓ | 2025 | 原库 | 10/8 |
| 17 | 3313310 | [Fishing The Abyss](https://store.steampowered.com/app/3313310/) | 87.95 | 95.2% (437) | - | ¥29 | ✓ | 2024 | 原库 | 10/8 |
| 18 | 3772810 | [Desktop Defender](https://store.steampowered.com/app/3772810/) | 87.91 | 92.3% (1,846) | - | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 19 | 4729050 | [摸鱼火车 Vibe Train](https://store.steampowered.com/app/4729050/) | 87.65 | 97.7% (175) | - | ¥28 | ✓ | 2026 | 原库 | 10/3 |
| 20 | 3213850 | [gogh: 虚拟形象与专注](https://store.steampowered.com/app/3213850/) | 87.6 | 90.7% (5,427) | 86%(1928) | ¥45 | ✓ | 2025 | 原库 | 10/8 |
| 21 | 2013730 | [Gourdlets](https://store.steampowered.com/app/2013730/) | 87.58 | 91.8% (2,077) | - | ¥22 | ✓ | 2024 | 原库 | 10/8 |
| 22 | 3363270 | [猫猫钓游记](https://store.steampowered.com/app/3363270/) | 87.39 | 91.8% (1,715) | - | ¥32 | ✓ | 2025 | 原库 | 10/8 |
| 23 | 2963540 | [佛系鱼塘](https://store.steampowered.com/app/2963540/) | 86.97 | 94.5% (364) | - | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 24 | 4960570 | [小贼修仙记](https://store.steampowered.com/app/4960570/) | 86.84 | 98.3% (118) | - | ¥22 | ✓ | 2026 | 原库 | 10/0 |
| 25 | 3820130 | [梦之球](https://store.steampowered.com/app/3820130/) | 86.53 | 93.7% (399) | - | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 26 | 3972410 | [Black Cat Book Club](https://store.steampowered.com/app/3972410/) | 86.06 | 97.4% (115) | - | ¥22 | ✓ | 2026 | 原库 | 10/1 |
| 27 | 4628250 | [How to Grow Your Sausage](https://store.steampowered.com/app/4628250/) | 84.9 | 95.0% (141) | - | ¥10.99 | ✗ | 2026 | 原库 | 8/4 |
| 28 | 3733510 | [扉之书](https://store.steampowered.com/app/3733510/) | 84.46 | 91.4% (373) | - | ¥12 | ✓ | 2026 | 原库 | 10/8 |
| 29 | 2834600 | [我的小小人生](https://store.steampowered.com/app/2834600/) | 83.94 | 88.6% (1,092) | - | ¥26 | ✓ | 2025 | 原库 | 10/8 |
| 30 | 4289410 | [小闹花园](https://store.steampowered.com/app/4289410/) | 83.86 | 93.9% (132) | - | ¥28 | ✓ | 2026 | 原库 | 10/8 |
| 31 | 4302940 | [Corner Market](https://store.steampowered.com/app/4302940/) | 81.61 | 90.1% (172) | - | ¥15 | ✓ | 2026 | 原库 | 10/7 |
| 32 | 3244210 | [Chonkers](https://store.steampowered.com/app/3244210/) | 80.89 | 86.3% (542) | - | ¥22 | ✗ | 2024 | 原库 | 10/8 |
| 33 | 3586060 | [桌宠屋](https://store.steampowered.com/app/3586060/) | 80.78 | 86.4% (493) | - | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 34 | 3411730 | [Desktop Fishing](https://store.steampowered.com/app/3411730/) | 80.69 | 87.0% (354) | - | ¥15.75 | ✓ | 2025 | 原库 | 10/8 |
| 35 | 3417120 | [湖畔酒馆](https://store.steampowered.com/app/3417120/) | 80.13 | 84.6% (884) | - | ¥22.21 | ✓ | 2025 | 原库 | 10/8 |
| 36 | 4842670 | [PC FISH: Taskbar Aquarium](https://store.steampowered.com/app/4842670/) | 79.52 | 83.4% (1,249) | - | 免费 | ✓ | 2026 | 原库 | 10/8 |
| 37 | 2452240 | [Desktop Mark](https://store.steampowered.com/app/2452240/) | 79.24 | 88.5% (113) | - | 免费 | ✓ | 2023 | 原库 | 9/8 |
| 38 | 3575790 | [小花园](https://store.steampowered.com/app/3575790/) | 78.77 | 84.0% (500) | - | ¥18 | ✓ | 2025 | 原库 | 10/8 |
| 39 | 1498060 | [Nanomon Virtual Pet](https://store.steampowered.com/app/1498060/) | 78.34 | 87.2% (117) | - | ¥53 | ✓ | 2025 | 原库 | 10/8 |
| 40 | 3437350 | [桌面鸟舍：小小鸟陪你摸大鱼](https://store.steampowered.com/app/3437350/) | 78.13 | 84.6% (260) | - | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 41 | 3625210 | [摸鱼小镇 Loafing Town](https://store.steampowered.com/app/3625210/) | 77.95 | 82.8% (570) | - | ¥29 | ✓ | 2025 | 原库 | 10/8 |
| 42 | 3841970 | [战斗吧！勇者学院](https://store.steampowered.com/app/3841970/) | 77.7 | 82.0% (799) | - | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 43 | 4225890 | [Desktop Detective](https://store.steampowered.com/app/4225890/) | 77.54 | 84.5% (206) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 44 | 5335850 | [深渊放置姬](https://store.steampowered.com/app/5335850/) | 77.47 | 84.5% (194) | - | ¥26 | ✓ | 2026 | 原库 | 10/8 |
| 45 | 3959890 | [敲敲打宝](https://store.steampowered.com/app/3959890/) | 77.21 | 80.9% (1,143) | - | ¥26 | ✓ | 2026 | 原库 | 10/8 |
| 46 | 4183770 | [CELESTAY Craft & Slowlife](https://store.steampowered.com/app/4183770/) | 77.18 | 84.1% (201) | - | ¥36 | ✓ | 2026 | 原库 | 10/8 |
| 47 | 2348540 | [桌宠大乱斗](https://store.steampowered.com/app/2348540/) | 77.11 | 81.5% (692) | - | ¥32 | ✓ | 2025 | 原库 | 10/8 |
| 48 | 3194550 | [Bao Bao's™ Cozy Laundromat](https://store.steampowered.com/app/3194550/) | 77.08 | 82.3% (429) | - | ¥18 | ✓ | 2025 | 原库 | 10/8 |
| 49 | 3395760 | [鱼我一起: 水愈时光](https://store.steampowered.com/app/3395760/) | 76.91 | 84.1% (176) | - | ¥39 | ✓ | 2025 | 原库 | 10/8 |
| 50 | 3894790 | [导师模拟器：桌面实验室](https://store.steampowered.com/app/3894790/) | 75.57 | 82.4% (176) | - | ¥29.99 | ✓ | 2026 | 原库 | 10/8 |
| 51 | 3447510 | [麦穗镇物语：放置好时光](https://store.steampowered.com/app/3447510/) | 75.4 | 80.9% (304) | - | ¥28 | ✓ | 2025 | 原库 | 10/8 |
| 52 | 3618880 | [你搁这养鱼呢](https://store.steampowered.com/app/3618880/) | 75.0 | 82.4% (136) | - | ¥22 | ✓ | 2025 | 原库 | 10/8 |
| 53 | 4209160 | [闲暇岛时光](https://store.steampowered.com/app/4209160/) | 74.64 | 82.7% (104) | - | ¥18 | ✓ | 2026 | 原库 | 10/7 |
| 54 | 5147000 | [白日梦猫：梦灵放置冒险](https://store.steampowered.com/app/5147000/) | 73.27 | 80.5% (118) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |

## 观察池：高口碑冷门新游 / 潜力股（评测 <100）（89 款）

全语言好评率 ≥80% 但评测基数不足 100 篇的新作或移植版，单独成池，避免小样本骑在万评经典头上。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5048740 | [西西弗斯放置（Sisyphus Idle）](https://store.steampowered.com/app/5048740/) | 85.42 | 100.0% (59) | - | ¥15 | ✓ | 2026 | 原库 | 10/0 |
| 2 | 4397220 | [My Little Ranch](https://store.steampowered.com/app/4397220/) | 84.87 | 100.0% (52) | - | ¥25 | ✓ | 2026 | 原库 | - |
| 3 | 3158070 | [死线勇者](https://store.steampowered.com/app/3158070/) | 84.7 | 97.4% (78) | - | ¥19.99 | ✓ | 2026 | 原库 | - |
| 4 | 3839360 | [小小鸟托邦](https://store.steampowered.com/app/3839360/) | 84.66 | 96.7% (90) | - | ¥36 | ✓ | 2026 | 原库 | - |
| 5 | 4009450 | [佩图尼亚的炼狱](https://store.steampowered.com/app/4009450/) | 84.6 | 96.6% (89) | - | ¥29 | ✓ | 2026 | 原库 | - |
| 6 | 5193770 | [恋恋垂钓录](https://store.steampowered.com/app/5193770/) | 84.51 | 100.0% (48) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 7 | 4188070 | [来吃！小兔面包房](https://store.steampowered.com/app/4188070/) | 84.31 | 100.0% (46) | - | ¥24 | ✓ | 2026 | 原库 | - |
| 8 | 3751430 | [Pocket Gecko](https://store.steampowered.com/app/3751430/) | 83.63 | 98.1% (53) | - | ¥18 | ✗ | 2025 | 原库 | - |
| 9 | 3681780 | [小微怪](https://store.steampowered.com/app/3681780/) | 83.34 | 96.8% (62) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 10 | 5278050 | [Fish Wrangler](https://store.steampowered.com/app/5278050/) | 83.14 | 95.8% (71) | - | 免费 | ✗ | 2026 | 原库 | - |
| 11 | 4145780 | [Abracademia](https://store.steampowered.com/app/4145780/) | 82.85 | 100.0% (34) | - | ¥25 | ✗ | 2026 | 原库 | - |
| 12 | 4438600 | [迷你扭蛋收藏家](https://store.steampowered.com/app/4438600/) | 82.69 | 97.8% (45) | - | ¥20.17 | ✓ | 2026 | 原库 | - |
| 13 | 5040220 | [HoloCozy](https://store.steampowered.com/app/5040220/) | 82.44 | 96.3% (54) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 14 | 5509920 | [Clock-Out Crew: 任务栏摸鱼挂机RPG](https://store.steampowered.com/app/5509920/) | 82.22 | 100.0% (30) | - | ¥15 | ✓ | 2026 | 原库 | - |
| 15 | 4238740 | [The Board is Yours](https://store.steampowered.com/app/4238740/) | 82.12 | 97.6% (41) | - | ¥12.50 | ✓ | 2026 | 原库 | 10/1 |
| 16 | 4585070 | [Boil Cabbage Make Soup](https://store.steampowered.com/app/4585070/) | 81.86 | 100.0% (28) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 17 | 4951840 | [Infi-Knight](https://store.steampowered.com/app/4951840/) | 81.86 | 100.0% (28) | - | ¥29 | ✗ | 2026 | 原库 | - |
| 18 | 4060780 | [Peckers](https://store.steampowered.com/app/4060780/) | 81.65 | 97.4% (38) | - | ¥22 | ✗ | 2026 | 原库 | - |
| 19 | 4353610 | [My Pocket Paradise](https://store.steampowered.com/app/4353610/) | 81.46 | 100.0% (26) | - | ¥10 | ✓ | 2026 | 原库 | - |
| 20 | 4681680 | [Cat Caffeine](https://store.steampowered.com/app/4681680/) | 81.46 | 100.0% (26) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 21 | 5009270 | [Daily Botanica](https://store.steampowered.com/app/5009270/) | 81.17 | 95.6% (45) | - | 免费 | ✓ | 2026 | 原库 | - |
| 22 | 5508060 | [再来亿竿](https://store.steampowered.com/app/5508060/) | 80.96 | 91.5% (94) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 23 | 3098750 | [Dino Market](https://store.steampowered.com/app/3098750/) | 80.84 | 94.2% (52) | - | ¥22 | ✗ | 2024 | 原库 | - |
| 24 | 4443690 | [角落小魔女](https://store.steampowered.com/app/4443690/) | 80.47 | 93.1% (58) | - | ¥19 | ✓ | 2026 | 原库 | - |
| 25 | 4414270 | [动物小超市](https://store.steampowered.com/app/4414270/) | 80.36 | 93.9% (49) | - | ¥26 | ✓ | 2026 | 原库 | - |
| 26 | 3330100 | [圆滚滚！丑蛙池塘](https://store.steampowered.com/app/3330100/) | 80.07 | 96.7% (30) | - | ¥26 | ✓ | 2025 | 原库 | - |
| 27 | 4663380 | [Hello Duck](https://store.steampowered.com/app/4663380/) | 80.07 | 96.7% (30) | - | ¥18 | ✗ | 2026 | 原库 | - |
| 28 | 4114490 | [Desktop Golf](https://store.steampowered.com/app/4114490/) | 80.07 | 96.7% (30) | - | ¥18 | ✓ | 2025 | 原库 | - |
| 29 | 5358610 | [桌面喵喵猫树](https://store.steampowered.com/app/5358610/) | 79.71 | 100.0% (19) | - | ¥19 | ✓ | 2026 | 原库 | - |
| 30 | 3979710 | [Cafe Cafe: Idle Bird Collector](https://store.steampowered.com/app/3979710/) | 79.52 | 91.0% (67) | - | ¥22 | ✗ | 2025 | 原库 | - |
| 31 | 3745020 | [虫族幸存者：无尽围攻](https://store.steampowered.com/app/3745020/) | 79.32 | 96.3% (27) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 32 | 4592560 | [Ratalorica](https://store.steampowered.com/app/4592560/) | 79.32 | 96.3% (27) | - | 免费 | ✗ | 2026 | 原库 | - |
| 33 | 3070310 | [Tiny Fishing Club](https://store.steampowered.com/app/3070310/) | 79.04 | 96.2% (26) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 34 | 2460660 | [A Dark Room ®](https://store.steampowered.com/app/2460660/) | 78.76 | 89.9% (69) | - | ¥29 | ✗ | 2023 | 补齐 | 10/7 |
| 35 | 3537140 | [Misty's Idle Fishing](https://store.steampowered.com/app/3537140/) | 78.69 | 100.0% (16) | - | ¥13 | ✗ | 2025 | 原库 | - |
| 36 | 4075630 | [Bloomies](https://store.steampowered.com/app/4075630/) | 78.69 | 100.0% (16) | - | ¥25 | ✓ | 2026 | 原库 | - |
| 37 | 4863540 | [Progress98](https://store.steampowered.com/app/4863540/) | 78.6 | 92.5% (40) | - | ¥18 | ✗ | 2026 | 原库 | 10/3 |
| 38 | 4901860 | [The Big Suck](https://store.steampowered.com/app/4901860/) | 78.55 | 90.7% (54) | - | ¥22 | ✓ | 2026 | 原库 | 10/5 |
| 39 | 3669020 | [Tiny Monster Haven](https://store.steampowered.com/app/3669020/) | 78.48 | 93.8% (32) | - | ¥33 | ✗ | 2026 | 原库 | - |
| 40 | 4067890 | [Tulip Season](https://store.steampowered.com/app/4067890/) | 78.44 | 95.8% (24) | - | ¥26 | ✗ | 2026 | 原库 | - |
| 41 | 3986830 | [咕呱？](https://store.steampowered.com/app/3986830/) | 78.3 | 100.0% (15) | - | ¥11 | ✓ | 2025 | 原库 | - |
| 42 | 4302490 | [我的放置魔女](https://store.steampowered.com/app/4302490/) | 78.21 | 93.5% (31) | - | ¥9 | ✓ | 2026 | 原库 | - |
| 43 | 4869070 | [挖个蛋](https://store.steampowered.com/app/4869070/) | 77.88 | 88.6% (70) | - | ¥29 | ✓ | 2026 | 原库 | - |
| 44 | 5071760 | [KICKSLAUGHT: Football Idle](https://store.steampowered.com/app/5071760/) | 77.87 | 100.0% (14) | - | ¥6 | ✓ | 2026 | 原库 | - |
| 45 | 4095710 | [Punch, Rest, Repeat](https://store.steampowered.com/app/4095710/) | 77.41 | 100.0% (13) | - | ¥18 | ✗ | 2025 | 原库 | - |
| 46 | 4604680 | [Tiny Tape Store](https://store.steampowered.com/app/4604680/) | 77.41 | 100.0% (13) | - | ¥28 | ✗ | 2026 | 原库 | - |
| 47 | 5062970 | [增量弹珠天堂](https://store.steampowered.com/app/5062970/) | 77.4 | 95.2% (21) | - | ¥19 | ✓ | 2026 | 原库 | 3/0 |
| 48 | 5379530 | [美少女放置PLAY](https://store.steampowered.com/app/5379530/) | 77.32 | 89.6% (48) | - | ¥25 | ✓ | 2026 | 原库 | - |
| 49 | 4946790 | [炼金之城](https://store.steampowered.com/app/4946790/) | 77.24 | 86.7% (90) | - | 免费 | ✓ | 2026 | 原库 | - |
| 50 | 3904080 | [海钓物语：猫小暖旅记](https://store.steampowered.com/app/3904080/) | 77.0 | 95.0% (20) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 51 | 2422470 | [Emojis vs Zombies](https://store.steampowered.com/app/2422470/) | 77.0 | 95.0% (20) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 52 | 4320620 | [Delegatory](https://store.steampowered.com/app/4320620/) | 76.34 | 100.0% (11) | - | ¥26 | ✗ | 2026 | 原库 | 8/0 |
| 53 | 4558350 | [Roll with Splonk](https://store.steampowered.com/app/4558350/) | 76.34 | 100.0% (11) | - | ¥19 | ✓ | 2026 | 原库 | 8/0 |
| 54 | 4761730 | [桌面小海缸](https://store.steampowered.com/app/4761730/) | 76.34 | 100.0% (11) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 55 | 4482480 | [Chess Kingdom](https://store.steampowered.com/app/4482480/) | 76.19 | 86.1% (72) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 56 | 3686480 | [Kernelbay](https://store.steampowered.com/app/3686480/) | 75.95 | 87.0% (54) | - | ¥15 | ✓ | 2026 | 原库 | - |
| 57 | 5029630 | [今天的冒险者公会也很和平](https://store.steampowered.com/app/5029630/) | 75.77 | 90.0% (30) | - | ¥19 | ✓ | 2026 | 原库 | - |
| 58 | 4688280 | [Desktop Oasis](https://store.steampowered.com/app/4688280/) | 75.71 | 100.0% (10) | - | ¥28 | ✓ | 2026 | 原库 | - |
| 59 | 3108330 | [桌面烟花大会](https://store.steampowered.com/app/3108330/) | 75.71 | 100.0% (10) | - | ¥29 | ✓ | 2026 | 原库 | - |
| 60 | 3165880 | [A Tiny Garden](https://store.steampowered.com/app/3165880/) | 75.71 | 100.0% (10) | - | ¥22 | ✗ | 2026 | 原库 | - |
| 61 | 5556830 | [桌面神国](https://store.steampowered.com/app/5556830/) | 75.71 | 100.0% (10) | - | ¥9.90 | ✓ | 2026 | 原库 | - |
| 62 | 4281800 | [Windowed Realms](https://store.steampowered.com/app/4281800/) | 75.64 | 94.1% (17) | - | ¥28 | ✓ | 2026 | 原库 | - |
| 63 | 3599510 | [oiia](https://store.steampowered.com/app/3599510/) | 75.53 | 87.8% (41) | - | ¥6.60 | ✓ | 2025 | 原库 | - |
| 64 | 3518340 | [Chill Fishing](https://store.steampowered.com/app/3518340/) | 75.43 | 85.3% (68) | - | 免费 | ✓ | 2026 | 原库 | - |
| 65 | 3720880 | [红鲤鱼与绿鲤鱼与鱼](https://store.steampowered.com/app/3720880/) | 75.1 | 93.8% (16) | - | ¥26 | ✓ | 2026 | 原库 | - |
| 66 | 4848460 | [Desktop Tower Survivor](https://store.steampowered.com/app/4848460/) | 74.03 | 87.1% (31) | - | 免费 | ✓ | 2026 | 原库 | - |
| 67 | 4498210 | [Desktop Pinforge](https://store.steampowered.com/app/4498210/) | 74.0 | 90.0% (20) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 68 | 4600920 | [CoreBreaker: Desktop Swarm](https://store.steampowered.com/app/4600920/) | 73.89 | 92.9% (14) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 69 | 4499040 | [史莱姆农场](https://store.steampowered.com/app/4499040/) | 73.45 | 89.5% (19) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 70 | 4553780 | [晶灵觉醒](https://store.steampowered.com/app/4553780/) | 73.19 | 92.3% (13) | - | ¥19 | ✓ | 2026 | 原库 | 8/1 |
| 71 | 4643120 | [Pier Pals](https://store.steampowered.com/app/4643120/) | 73.19 | 92.3% (13) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 72 | 4904570 | [Taskbar Legends](https://store.steampowered.com/app/4904570/) | 72.72 | 81.0% (79) | - | 免费 | ✓ | 2026 | 原库 | - |
| 73 | 4627270 | [Firewall Breaker](https://store.steampowered.com/app/4627270/) | 72.42 | 91.7% (12) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 74 | 3923900 | [GrowBud](https://store.steampowered.com/app/3923900/) | 72.42 | 91.7% (12) | - | ¥29 | ✓ | 2026 | 原库 | - |
| 75 | 4790650 | [锻造少女](https://store.steampowered.com/app/4790650/) | 72.42 | 91.7% (12) | - | ¥10 | ✓ | 2026 | 原库 | - |
| 76 | 4994890 | [成为黑洞](https://store.steampowered.com/app/4994890/) | 72.39 | 80.8% (73) | - | ¥19 | ✓ | 2026 | 原库 | 10/5 |
| 77 | 3527650 | [Taskbar Looters](https://store.steampowered.com/app/3527650/) | 72.22 | 88.2% (17) | - | 免费 | ✓ | 2025 | 原库 | - |
| 78 | 4516860 | [RuneClick](https://store.steampowered.com/app/4516860/) | 71.55 | 90.9% (11) | - | ¥29 | ✓ | 2026 | 原库 | - |
| 79 | 5135740 | [Dungeoneers Idle](https://store.steampowered.com/app/5135740/) | 71.55 | 90.9% (11) | - | ¥42 | ✓ | 2026 | 原库 | - |
| 80 | 5375180 | [TaskBar VendingMachine](https://store.steampowered.com/app/5375180/) | 71.55 | 90.9% (11) | - | 免费 | ✓ | 2026 | 原库 | - |
| 81 | 4529100 | [Idle DeepMiner](https://store.steampowered.com/app/4529100/) | 71.26 | 82.4% (34) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 82 | 4136410 | [Idle Rat: Island Digger](https://store.steampowered.com/app/4136410/) | 70.57 | 90.0% (10) | - | ¥22 | ✓ | 2026 | 原库 | - |
| 83 | 4324300 | [我的小宇宙](https://store.steampowered.com/app/4324300/) | 70.33 | 84.2% (19) | - | ¥10 | ✓ | 2026 | 原库 | - |
| 84 | 3972520 | [创世神器：放置沙盒模拟器（文字游戏制作大师）](https://store.steampowered.com/app/3972520/) | 69.91 | 85.7% (14) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 85 | 5340680 | [Tiny Ring Defense](https://store.steampowered.com/app/5340680/) | 67.93 | 81.2% (16) | - | ¥18 | ✓ | 2026 | 原库 | - |
| 86 | 5213660 | [Gundrobe: an Incremental Gun Builder](https://store.steampowered.com/app/5213660/) | 67.93 | 83.3% (12) | - | ¥18 | ✓ | 2026 | 原库 | 7/2 |
| 87 | 3109830 | [Peacequarium](https://store.steampowered.com/app/3109830/) | 66.76 | 81.8% (11) | - | ¥29 | ✗ | 2025 | 原库 | - |
| 88 | 4080870 | [bobanook!](https://store.steampowered.com/app/4080870/) | 66.76 | 81.8% (11) | - | ¥15 | ✓ | 2026 | 原库 | - |
| 89 | 4898890 | [FIRE. HOLD. REPEAT.](https://store.steampowered.com/app/4898890/) | 65.42 | 80.0% (10) | - | ¥47 | ✓ | 2026 | 原库 | - |

## 建议移出「数值增量」专题的误判 / 序章（7 款）

经核查属于试玩序章、纯放置修仙养成或大杂烩养成类，建议移出数值增量主推池。

| AppID | 游戏名 | 全语言口碑 | 移出原因 |
|---|---|---|---|
| 1275670 | [Outcore: Desktop Adventure](https://store.steampowered.com/app/1275670/) | 96.9%（20,528 评） | 《Outcore: Desktop Adventure》是把桌面当舞台的 Meta 剧情解谜/动作冒险，需全程投入，无桌面挂机循环（Gemini 复核，中位 3.7h） |
| 3121470 | [色度零 Chroma Zero](https://store.steampowered.com/app/3121470/) | 95.6%（339 评） | 《色度零 Chroma Zero》经资料包核查实际为第一人称色彩箱庭知识锁解谜游戏，非数值增量游戏 |
| 4885010 | [Daymark](https://store.steampowered.com/app/4885010/) | 92.8%（139 评） | 《Daymark》为 Bongo Cat 式桌面伙伴+德州/麻将/斗地主小游戏+状态面板，无数值成长循环，实为桌宠工具箱 |
| 2399310 | [Lhama Clicker Prologue](https://store.steampowered.com/app/2399310/) | 91.7%（133 评） | 免费序章/试玩版（Lhama Clicker Prologue），非正式完整游戏 |
| 5001630 | [嘉豪](https://store.steampowered.com/app/5001630/) | 88.1%（277 评） | 《嘉豪》为玩梗桌宠+番茄钟/待办/便签/棋牌/模拟炒股大杂烩（中位 2.5h），偏桌宠与效率工具 |
| 4364930 | [Birb](https://store.steampowered.com/app/4364930/) | 85.0%（693 评） | 《Birb》为进化+地牢+钓鱼+水族馆+多人聊天大杂烩，偏放置养成而非核心数值增量 |
| 3723680 | [你的另一个老婆](https://store.steampowered.com/app/3723680/) | 84.1%（164 评） | 《你的另一个老婆》为桌面陪玩小游戏/换装桌宠，无数值成长 |

## 全语言 80% 以下归档池（90 款，不进入主推）

| AppID | 游戏名 | 全语言口碑 | 简中口碑 | 原价 |
|---|---|---|---|---|
| 1827980 | [Idle Spiral](https://store.steampowered.com/app/1827980/) | 79.5% (2,106) | - | 免费 |
| 2302990 | [Vacuum Warrior - Idle Game](https://store.steampowered.com/app/2302990/) | 79.7% (1,038) | - | 免费 |
| 3659410 | [幻兽大农场：放置好时光](https://store.steampowered.com/app/3659410/) | 78.6% (1,341) | - | ¥32 |
| 1013320 | [火之石 – 放置点击英雄RPG](https://store.steampowered.com/app/1013320/) | 76.8% (7,687) | 75% | 免费 |
| 1371630 | [Incremental Adventures](https://store.steampowered.com/app/1371630/) | 78.0% (888) | - | 免费 |
| 4038990 | [Crusaders Quest : Mini](https://store.steampowered.com/app/4038990/) | 78.4% (569) | - | 免费 |
| 3896460 | [Farlands: Tiny Harvest](https://store.steampowered.com/app/3896460/) | 79.1% (350) | - | 免费 |
| 4126220 | [克鲁赛德战记 : 英雄之城](https://store.steampowered.com/app/4126220/) | 76.3% (2,872) | 71% | ¥30 |
| 1369470 | [Pincremental](https://store.steampowered.com/app/1369470/) | 76.9% (745) | - | 免费 |
| 4428630 | [My Fire Is Bigger Than Yours](https://store.steampowered.com/app/4428630/) | 77.9% (289) | - | ¥22 |
| 3557690 | [我的动物公司](https://store.steampowered.com/app/3557690/) | 78.7% (136) | - | ¥22 |
| 3689560 | [桌面鱼老板：放置好时光](https://store.steampowered.com/app/3689560/) | 76.9% (286) | - | ¥28 |
| 4794170 | [Swarmslam](https://store.steampowered.com/app/4794170/) | 78.9% (90) | - | ¥22 |
| 4282780 | [幻想放置远征队](https://store.steampowered.com/app/4282780/) | 74.7% (786) | - | ¥36 |
| 4081590 | [方寸牌局](https://store.steampowered.com/app/4081590/) | 78.4% (88) | - | ¥22 |
| 3552310 | [Synergism](https://store.steampowered.com/app/3552310/) | 75.1% (386) | - | 免费 |
| 1690710 | [增量史诗英雄2 - Incremental Epic Hero 2](https://store.steampowered.com/app/1690710/) | 73.0% (2,102) | - | 免费 |
| 5135440 | [桌面-DPS：黄昏远征队](https://store.steampowered.com/app/5135440/) | 72.8% (2,040) | 67% | 免费 |
| 4559050 | [Idle Xanxia](https://store.steampowered.com/app/4559050/) | 77.2% (92) | - | ¥18 |
| 3920420 | [Spacenap](https://store.steampowered.com/app/3920420/) | 79.5% (44) | - | ¥15 |
| 4319660 | [Moon Garden](https://store.steampowered.com/app/4319660/) | 77.2% (79) | - | ¥29 |
| 764030 | [Realm Revolutions](https://store.steampowered.com/app/764030/) | 73.3% (431) | - | 免费 |
| 5007580 | [Path of the Incremental Cultivator](https://store.steampowered.com/app/5007580/) | 75.2% (129) | - | 免费 |
| 4429440 | [Void Core](https://store.steampowered.com/app/4429440/) | 79.4% (34) | - | ¥15 |
| 5097630 | [Swarm Idle](https://store.steampowered.com/app/5097630/) | 76.9% (52) | - | ¥22 |
| 4303660 | [Wartide](https://store.steampowered.com/app/4303660/) | 76.5% (51) | - | ¥19 |
| 3122460 | [桌面副本物语：放置好时光](https://store.steampowered.com/app/3122460/) | 70.8% (758) | - | ¥36 |
| 3778040 | [修罗的杀阵：桌面拉面食堂](https://store.steampowered.com/app/3778040/) | 73.2% (127) | - | ¥15 |
| 5011370 | [Lowbar Legends](https://store.steampowered.com/app/5011370/) | 74.6% (67) | - | 免费 |
| 3590780 | [娜娜小筑](https://store.steampowered.com/app/3590780/) | 72.7% (121) | - | ¥33 |
| 1690730 | [Incremental Cubes](https://store.steampowered.com/app/1690730/) | 69.6% (1,101) | - | 免费 |
| 3209160 | [Grandpa's Bee Haven](https://store.steampowered.com/app/3209160/) | 78.9% (19) | - | ¥29 |
| 3894960 | [Desktop Snail Assassin](https://store.steampowered.com/app/3894960/) | 78.9% (19) | - | 免费 |
| 5219900 | [桌面奇点](https://store.steampowered.com/app/5219900/) | 72.9% (85) | - | ¥26 |
| 3658030 | [Desktop Hellfarmer](https://store.steampowered.com/app/3658030/) | 75.8% (33) | - | ¥15 |
| 3479050 | [舌尖游歌](https://store.steampowered.com/app/3479050/) | 72.3% (101) | - | ¥18 |
| 4502210 | [Goblin Attack](https://store.steampowered.com/app/4502210/) | 72.4% (76) | - | ¥18 |
| 4780870 | [Aleef: Desktop Pet Collector](https://store.steampowered.com/app/4780870/) | 71.2% (118) | - | ¥25 |
| 4355950 | [Clicker Kids](https://store.steampowered.com/app/4355950/) | 71.4% (98) | - | 免费 |
| 4892010 | [Bomb Farm](https://store.steampowered.com/app/4892010/) | 68.4% (918) | - | 免费 |
| 5091900 | [Prigod Idle](https://store.steampowered.com/app/5091900/) | 78.6% (14) | - | ¥33 |
| 393530 | [Insanity Clicker](https://store.steampowered.com/app/393530/) | 67.3% (3,383) | 64% | 免费 |
| 2355250 | [Idle Biceps](https://store.steampowered.com/app/2355250/) | 70.3% (128) | - | ¥18 |
| 4864900 | [戴森球：桌面工厂](https://store.steampowered.com/app/4864900/) | 75.0% (24) | - | ¥26 |
| 4530340 | [点击物理 Physics Clicker](https://store.steampowered.com/app/4530340/) | 76.5% (17) | - | ¥15 |
| 4330860 | [Desktop Nard: Dice Idle](https://store.steampowered.com/app/4330860/) | 69.9% (133) | - | ¥22 |
| 4579750 | [Idle Knight](https://store.steampowered.com/app/4579750/) | 70.3% (101) | - | 免费 |
| 4275130 | [My Tiny Grocery Store - Desktop Idle Supermarket Game](https://store.steampowered.com/app/4275130/) | 73.9% (23) | - | ¥22 |
| 4565910 | [Hamster Pet: Desktop Companion](https://store.steampowered.com/app/4565910/) | 71.4% (35) | - | 免费 |
| 2978180 | [Desktop Cat Cafe](https://store.steampowered.com/app/2978180/) | 68.9% (90) | - | ¥42 |
| 5033210 | [Desk Top Racer](https://store.steampowered.com/app/5033210/) | 66.7% (423) | - | 免费 |
| 3952880 | [Chill & Reel](https://store.steampowered.com/app/3952880/) | 70.5% (44) | - | ¥29 |
| 4522510 | [Kill the Lich Idle](https://store.steampowered.com/app/4522510/) | 68.1% (119) | - | 免费 |
| 4632540 | [Fellwood](https://store.steampowered.com/app/4632540/) | 67.5% (114) | - | ¥29 |
| 1516490 | [CompactO - Idle Game](https://store.steampowered.com/app/1516490/) | 67.9% (81) | - | ¥15 |
| 4255490 | [Idle Cats Dungeon](https://store.steampowered.com/app/4255490/) | 67.7% (62) | - | 免费 |
| 4616840 | [Desk Space: Idle Spacefleet clicker](https://store.steampowered.com/app/4616840/) | 66.2% (142) | - | ¥22 |
| 4970630 | [Beellionaire Incremental: Bee Simulator](https://store.steampowered.com/app/4970630/) | 67.1% (70) | - | ¥28 |
| 3719580 | [我的小小花园](https://store.steampowered.com/app/3719580/) | 66.7% (75) | - | ¥12 |
| 3326530 | [My Taskbar Farm](https://store.steampowered.com/app/3326530/) | 69.6% (23) | - | ¥18 |
| 4307060 | [重生之我在桌面修仙](https://store.steampowered.com/app/4307060/) | 72.7% (11) | - | 免费 |
| 4388810 | [Reptilarium](https://store.steampowered.com/app/4388810/) | 71.4% (14) | - | ¥33 |
| 5387930 | [仙山有闲人](https://store.steampowered.com/app/5387930/) | 68.4% (19) | - | ¥15 |
| 4296280 | [Amphibarium](https://store.steampowered.com/app/4296280/) | 68.4% (19) | - | ¥33 |
| 4508760 | [Dinosaurium](https://store.steampowered.com/app/4508760/) | 69.2% (13) | - | ¥33 |
| 4459990 | [摸鱼幸存者](https://store.steampowered.com/app/4459990/) | 66.7% (24) | - | ¥15 |
| 4275000 | [Desktop Island: Idle Together!](https://store.steampowered.com/app/4275000/) | 66.7% (21) | - | ¥22 |
| 4997960 | [FarmWings](https://store.steampowered.com/app/4997960/) | 64.6% (48) | - | 免费 |
| 4335620 | [Lootborne](https://store.steampowered.com/app/4335620/) | 61.4% (508) | - | ¥11 |
| 4335540 | [Lepidarium](https://store.steampowered.com/app/4335540/) | 65.2% (23) | - | ¥33 |
| 5168580 | [Blooby Idle](https://store.steampowered.com/app/5168580/) | 66.7% (12) | - | 免费 |
| 3360230 | [Dookie Clicker](https://store.steampowered.com/app/3360230/) | 63.6% (33) | - | 免费 |
| 3187730 | [Clicker Clicker Clicker](https://store.steampowered.com/app/3187730/) | 61.5% (130) | - | ¥15 |
| 3706590 | [毛茸茸食堂物语](https://store.steampowered.com/app/3706590/) | 60.4% (268) | - | ¥28 |
| 5332430 | [Kur - Endless Descent](https://store.steampowered.com/app/5332430/) | 62.0% (50) | - | 免费 |
| 4199070 | [Aviarium](https://store.steampowered.com/app/4199070/) | 63.0% (27) | - | ¥33 |
| 4283650 | [悠闲采矿](https://store.steampowered.com/app/4283650/) | 61.9% (42) | - | ¥29 |
| 4348570 | [Idle Dyson Swarm](https://store.steampowered.com/app/4348570/) | 60.2% (108) | - | 免费 |
| 4381180 | [Coin Harvest](https://store.steampowered.com/app/4381180/) | 60.0% (105) | - | ¥18 |
| 5194330 | [AFK - Army For Keyboard](https://store.steampowered.com/app/5194330/) | 61.9% (21) | - | ¥15 |
| 3595460 | [售货机大亨：桌面小世界](https://store.steampowered.com/app/3595460/) | 59.5% (74) | - | ¥18 |
| 4529260 | [无尽地下城：放置冒险](https://store.steampowered.com/app/4529260/) | 60.9% (23) | - | ¥22 |
| 5052450 | [挂币英雄](https://store.steampowered.com/app/5052450/) | 57.9% (515) | - | 免费 |
| 4210010 | [增量无限](https://store.steampowered.com/app/4210010/) | 57.8% (180) | - | ¥22 |
| 4386090 | [How To Destroy A City](https://store.steampowered.com/app/4386090/) | 57.7% (111) | - | ¥22 |
| 4181930 | [Idle Defragmenter 95](https://store.steampowered.com/app/4181930/) | 60.0% (10) | - | ¥15 |
| 2402710 | [DPS IDLE 2](https://store.steampowered.com/app/2402710/) | 55.2% (656) | - | 免费 |
| 4903220 | [TaskBound Saga](https://store.steampowered.com/app/4903220/) | 54.0% (63) | - | ¥13 |
| 3993510 | [Project Chromata](https://store.steampowered.com/app/3993510/) | 53.6% (97) | - | 免费 |
| 4224490 | [Internet Cafe 98](https://store.steampowered.com/app/4224490/) | 74.4% (277) | - | ¥29 |

## 小黑盒四篇强主题专题选题规划（每篇 10 款，总字数约 2,500–3,500 字）

### 小黑盒专题 1：周末一口气爽完！10 款高口碑短篇主动增量游戏推荐
- 目标受众：想花 2–8 小时体验密集正反馈、有明确结局、不想被无限挂机绑架的盒友

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | 龟龟潜海记 Shelldiver (`3862670`) | A 档（180–280 字） | 98.7% (18,475) | ¥15 | ✓ | [briefs/3862670.md](../briefs/3862670.md) |
| 2 | Nodebuster (`3107330`) | A 档（180–280 字） | 97.2% (14,320) | ¥15 | ✗ | [briefs/3107330.md](../briefs/3107330.md) |
| 3 | Digseum (`3361470`) | A 档（180–280 字） | 97.5% (8,296) | ¥15 | ✗ | [briefs/3361470.md](../briefs/3361470.md) |
| 4 | Berry Bury Berry (`3370870`) | A 档（180–280 字） | 98.0% (9,993) | ¥33 | ✓ | [briefs/3370870.md](../briefs/3370870.md) |
| 5 | 摩天法师塔 Tower Wizard (`3372980`) | A 档（180–280 字） | 96.5% (9,438) | ¥15 | ✓ | [briefs/3372980.md](../briefs/3372980.md) |
| 6 | Magic Archery (`2905170`) | A 档（180–280 字） | 98.3% (8,826) | 免费 | ✗ | [briefs/2905170.md](../briefs/2905170.md) |
| 7 | Keep on Mining! (`3769130`) | A 档（180–280 字） | 93.3% (8,607) | ¥22 | ✓ | [briefs/3769130.md](../briefs/3769130.md) |
| 8 |  考古致富:挖出个博物馆 (`4304900`) | A 档（180–280 字） | 95.6% (1,101) | ¥29.99 | ✓ | [briefs/4304900.md](../briefs/4304900.md) |
| 9 | To The Core (`1988550`) | A 档（180–280 字） | 92.1% (5,234) | ¥33 | ✗ | [briefs/1988550.md](../briefs/1988550.md) |
| 10 | A Game About Feeding A Black Hole (`3694480`) | A 档（180–280 字） | 88.5% (3,924) | ¥29 | ✓ | [briefs/3694480.md](../briefs/3694480.md) |

### 小黑盒专题 2：越玩数字越离谱！10 款耐玩几十到上千小时的硬核增量游戏
- 目标受众：喜欢多层转生、自动化构筑、慢慢看数字量级起飞的长线玩家

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Cookie Clicker (`1454400`) | S 档（280–400 字） | 96.2% (97,546) | ¥22 | ✓ | [briefs/1454400.md](../briefs/1454400.md) |
| 2 | Antimatter Dimensions (`1399720`) | S 档（280–400 字） | 91.6% (5,028) | 免费 | ✗ | [briefs/1399720.md](../briefs/1399720.md) |
| 3 | 糯米团子历代记 (`1473350`) | S 档（280–400 字） | 94.4% (9,966) | ¥28 | ✓ | [briefs/1473350.md](../briefs/1473350.md) |
| 4 | Leaf Blower Revolution - Idle Game (`1468260`) | S 档（280–400 字） | 94.0% (29,280) | 免费 | ✗ | [briefs/1468260.md](../briefs/1468260.md) |
| 5 | Unnamed Space Idle (`2471100`) | S 档（280–400 字） | 91.8% (4,956) | 免费 | ✓ | [briefs/2471100.md](../briefs/2471100.md) |
| 6 | Upload Labs (`3606890`) | S 档（280–400 字） | 91.2% (9,409) | 免费 | ✗ | [briefs/3606890.md](../briefs/3606890.md) |
| 7 | Revolution Idle (`2763740`) | S 档（280–400 字） | 86.3% (13,869) | 免费 | ✓ | [briefs/2763740.md](../briefs/2763740.md) |
| 8 | Magic Research 2 (`2864890`) | S 档（280–400 字） | 92.9% (630) | ¥26 | ✗ | [briefs/2864890.md](../briefs/2864890.md) |
| 9 | Orb of Creation (`1910680`) | S 档（280–400 字） | 83.6% (2,361) | ¥48 | ✗ | [briefs/1910680.md](../briefs/1910680.md) |
| 10 | 矮人吞山 (`4078200`) | S 档（280–400 字） | 82.4% (1,468) | ¥36 | ✓ | [briefs/4078200.md](../briefs/4078200.md) |

### 小黑盒专题 3：零门槛入坑！10 款真正良心的 Steam 免费高分增量游戏
- 目标受众：想先白嫖体验增量乐趣、怕踩逼氪坑的盒友

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Magic Archery (`2905170`) | A 档（180–280 字） | 98.3% (8,826) | 免费 | ✗ | [briefs/2905170.md](../briefs/2905170.md) |
| 2 | Antimatter Dimensions (`1399720`) | S 档（280–400 字） | 91.6% (5,028) | 免费 | ✗ | [briefs/1399720.md](../briefs/1399720.md) |
| 3 | Leaf Blower Revolution - Idle Game (`1468260`) | S 档（280–400 字） | 94.0% (29,280) | 免费 | ✗ | [briefs/1468260.md](../briefs/1468260.md) |
| 4 | NGU IDLE (`1147690`) | S 档（280–400 字） | 95.4% (13,973) | 免费 | ✗ | [briefs/1147690.md](../briefs/1147690.md) |
| 5 | Bitburner (`1812820`) | S 档（280–400 字） | 94.5% (8,223) | 免费 | ✗ | [briefs/1812820.md](../briefs/1812820.md) |
| 6 | Unnamed Space Idle (`2471100`) | S 档（280–400 字） | 91.8% (4,956) | 免费 | ✓ | [briefs/2471100.md](../briefs/2471100.md) |
| 7 | Upload Labs (`3606890`) | S 档（280–400 字） | 91.2% (9,409) | 免费 | ✗ | [briefs/3606890.md](../briefs/3606890.md) |
| 8 | Trimps (`1877960`) | S 档（280–400 字） | 90.2% (1,619) | 免费 | ✗ | [briefs/1877960.md](../briefs/1877960.md) |
| 9 | Revolution Idle (`2763740`) | S 档（280–400 字） | 86.3% (13,869) | 免费 | ✓ | [briefs/2763740.md](../briefs/2763740.md) |
| 10 | Realm Grinder (`610080`) | S 档（280–400 字） | 86.7% (8,079) | 免费 | ✗ | [briefs/610080.md](../briefs/610080.md) |

### 小黑盒专题 4：上班摸鱼不挡屏幕！桌面常驻轻增量 + 2026 冷门潜力新作盘点
- 目标受众：需要贴边挂机不打扰工作的打工人，以及爱淘冷门新作的增量老玩家

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Rusty's Retirement (`2666510`) | B 档（100–170 字） | 96.4% (14,498) | ¥29 | ✓ | [briefs/2666510.md](../briefs/2666510.md) |
| 2 | 青蛙的空之绿洲 (`3416070`) | B 档（100–170 字） | 95.2% (4,263) | ¥15 | ✓ | [briefs/3416070.md](../briefs/3416070.md) |
| 3 | 西西弗斯放置（Sisyphus Idle） (`5048740`) | B 档（100–170 字） | 100.0% (59) | ¥15 | ✓ | [briefs/5048740.md](../briefs/5048740.md) |
| 4 | Progress98 (`4863540`) | B 档（100–170 字） | 92.5% (40) | ¥18 | ✗ | [briefs/4863540.md](../briefs/4863540.md) |
| 5 | The Board is Yours (`4238740`) | B 档（100–170 字） | 97.6% (41) | ¥12.50 | ✓ | [briefs/4238740.md](../briefs/4238740.md) |
| 6 | Stick A Fork (`5345040`) | A 档（180–280 字） | 97.8% (268) | ¥22 | ✓ | [briefs/5345040.md](../briefs/5345040.md) |
| 7 | The Big Suck (`4901860`) | B 档（100–170 字） | 90.7% (54) | ¥22 | ✓ | [briefs/4901860.md](../briefs/4901860.md) |
| 8 | Flippant (`4323290`) | A 档（180–280 字） | 95.6% (228) | ¥15 | ✗ | [briefs/4323290.md](../briefs/4323290.md) |
| 9 | Unfair Flips (`3925760`) | A 档（180–280 字） | 87.4% (2,839) | ¥11 | ✗ | [briefs/3925760.md](../briefs/3925760.md) |
| 10 | What the Buck?! (`4832970`) | A 档（180–280 字） | 88.8% (519) | ¥28 | ✓ | [briefs/4832970.md](../briefs/4832970.md) |
