# 重构后增量游戏分赛道总览与小黑盒专题规划

排序统一采用 **SteamDB Rating（贝叶斯平滑评分）**，彻底解决“11 篇 100% 霸榜”和“简中/全语言口径混排”两大历史缺陷。

## 赛道一：长线多层转生与策略深度增量（评测 ≥100）（40 款）

以多层转生、自动化构筑、几十至上千小时长线数值推进为核心的经典与硬核增量游戏。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1454400 | [Cookie Clicker](https://store.steampowered.com/app/1454400/) | 94.71 | 96.2% (97,523) | 95%(3931) | ¥22 | ✓ | 2021 | 原库 | 10/8 |
| 2 | 1147690 | [NGU IDLE](https://store.steampowered.com/app/1147690/) | 92.81 | 95.4% (13,972) | 92%(276) | 免费 | ✗ | 2019 | 原库 | 10/8 |
| 3 | 1468260 | [Leaf Blower Revolution - Idle Game](https://store.steampowered.com/app/1468260/) | 91.97 | 94.0% (29,278) | 91%(250) | 免费 | ✗ | 2020 | 原库 | 10/8 |
| 4 | 1535560 | [Farmer Against Potatoes Idle](https://store.steampowered.com/app/1535560/) | 91.64 | 94.5% (8,666) | 92%(667) | 免费 | ✓ | 2024 | 原库 | 10/8 |
| 5 | 1473350 | [糯米团子历代记](https://store.steampowered.com/app/1473350/) | 91.62 | 94.4% (9,965) | 90%(829) | ¥28 | ✓ | 2023 | 原库 | 10/8 |
| 6 | 1812820 | [Bitburner](https://store.steampowered.com/app/1812820/) | 91.52 | 94.5% (8,221) | - | 免费 | ✗ | 2021 | 补齐 | 10/8 |
| 7 | 946050 | [Soda Dungeon 2](https://store.steampowered.com/app/946050/) | 90.75 | 93.9% (6,254) | 95%(649) | 免费 | ✓ | 2020 | 原库 | 10/8 |
| 8 | 1980530 | [Kiwi Clicker - Juiced Up](https://store.steampowered.com/app/1980530/) | 88.85 | 93.4% (1,777) | - | ¥22 | ✓ | 2022 | 原库 | 10/8 |
| 9 | 2471100 | [Unnamed Space Idle](https://store.steampowered.com/app/2471100/) | 88.6 | 91.8% (4,956) | 92%(588) | 免费 | ✓ | 2023 | 补齐 | 10/8 |
| 10 | 3606890 | [Upload Labs](https://store.steampowered.com/app/3606890/) | 88.55 | 91.2% (9,400) | 90%(201) | 免费 | ✗ | 2025 | 补齐 | 10/8 |
| 11 | 1399720 | [Antimatter Dimensions](https://store.steampowered.com/app/1399720/) | 88.41 | 91.6% (5,027) | 96%(244) | 免费 | ✗ | 2022 | 原库 | 10/8 |
| 12 | 363970 | [Clicker Heroes](https://store.steampowered.com/app/363970/) | 87.96 | 89.3% (68,033) | 90%(6225) | 免费 | ✓ | 2015 | 原库 | 10/8 |
| 13 | 977400 | [Cell to Singularity - Evolution Never Ends](https://store.steampowered.com/app/977400/) | 87.55 | 89.3% (31,511) | 89%(4602) | 免费 | ✓ | 2021 | 原库 | 10/8 |
| 14 | 3788420 | [Scratch Inc.](https://store.steampowered.com/app/3788420/) | 87.08 | 91.0% (2,414) | - | 免费 | ✓ | 2025 | 原库 | 10/8 |
| 15 | 1267910 | [Melvor Idle 梅尔沃放置](https://store.steampowered.com/app/1267910/) | 86.93 | 89.1% (15,726) | 84%(3340) | ¥42 | ✓ | 2021 | 原库 | 10/8 |
| 16 | 2864890 | [Magic Research 2](https://store.steampowered.com/app/2864890/) | 86.69 | 92.8% (629) | - | ¥26 | ✗ | 2024 | 补齐 | 10/8 |
| 17 | 1877960 | [Trimps](https://store.steampowered.com/app/1877960/) | 85.89 | 90.2% (1,619) | - | 免费 | ✗ | 2022 | 补齐 | 10/8 |
| 18 | 2207490 | [工业小镇：放置版](https://store.steampowered.com/app/2207490/) | 85.66 | 90.3% (1,292) | - | ¥22 | ✓ | 2024 | 原库 | 10/8 |
| 19 | 346900 | [AdVenture Capitalist](https://store.steampowered.com/app/346900/) | 85.45 | 86.7% (68,118) | 78%(650) | 免费 | ✗ | 2015 | 救回 | 10/8 |
| 20 | 610080 | [Realm Grinder](https://store.steampowered.com/app/610080/) | 84.27 | 86.7% (8,079) | 86%(361) | 免费 | ✗ | 2017 | 原库 | 10/8 |
| 21 | 2763740 | [Revolution Idle](https://store.steampowered.com/app/2763740/) | 84.23 | 86.3% (13,847) | 67%(485) ⚠️ | 免费 | ✓ | 2025 | 救回 | 10/8 |
| 22 | 1011510 | [Wizard And Minion Idle](https://store.steampowered.com/app/1011510/) | 84.22 | 89.3% (881) | - | 免费 | ✗ | 2019 | 原库 | 10/8 |
| 23 | 1097410 | [Kittens Game](https://store.steampowered.com/app/1097410/) | 83.99 | 95.1% (103) | - | ¥33 | ✓ | 2026 | 原库 | 10/4 |
| 24 | 3936270 | [不管了先把游戏做完上线 / It's Fine](https://store.steampowered.com/app/3936270/) | 83.78 | 89.2% (713) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 25 | 1891700 | [Tap Ninja - Idle game](https://store.steampowered.com/app/1891700/) | 83.07 | 85.2% (11,286) | 75%(820) ⚠️ | 免费 | ✓ | 2022 | 救回 | 10/8 |
| 26 | 2311680 | [Magic Research](https://store.steampowered.com/app/2311680/) | 82.97 | 89.3% (430) | - | ¥22 | ✗ | 2023 | 原库 | 10/8 |
| 27 | 992070 | [Idle Wizard](https://store.steampowered.com/app/992070/) | 82.06 | 85.7% (2,023) | - | 免费 | ✓ | 2019 | 原库 | 10/8 |
| 28 | 612020 | [Zombidle : REMONSTERED](https://store.steampowered.com/app/612020/) | 81.82 | 85.4% (1,989) | - | 免费 | ✓ | 2017 | 原库 | 10/8 |
| 29 | 4992770 | [无限轮回：增量](https://store.steampowered.com/app/4992770/) | 80.47 | 89.9% (119) | - | ¥18 | ✓ | 2026 | 原库 | 10/8 |
| 30 | 1482860 | [Idle Research](https://store.steampowered.com/app/1482860/) | 80.38 | 83.8% (2,093) | - | 免费 | ✗ | 2022 | 原库 | 10/8 |
| 31 | 1593350 | [Increlution](https://store.steampowered.com/app/1593350/) | 80.34 | 84.3% (1,282) | - | ¥18 | ✗ | 2021 | 原库 | 10/8 |
| 32 | 1910680 | [Orb of Creation](https://store.steampowered.com/app/1910680/) | 80.33 | 83.6% (2,361) | - | ¥48 | ✗ | 2026 | 原库 | 10/8 |
| 33 | 4573090 | [米粒新世界](https://store.steampowered.com/app/4573090/) | 79.88 | 85.6% (443) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 34 | 1814010 | [Stuck In Time](https://store.steampowered.com/app/1814010/) | 79.62 | 83.8% (1,065) | - | ¥32 | ✗ | 2021 | 原库 | 10/8 |
| 35 | 1353300 | [闲置猎手](https://store.steampowered.com/app/1353300/) | 78.96 | 80.7% (13,556) | 60%(445) ⚠️ | 免费 | ✓ | 2020 | 补齐 | 10/8 |
| 36 | 4078200 | [矮人吞山](https://store.steampowered.com/app/4078200/) | 78.82 | 82.4% (1,468) | - | ¥36 | ✓ | 2026 | 原库 | 10/8 |
| 37 | 4009730 | [Feed the Reactor](https://store.steampowered.com/app/4009730/) | 78.16 | 82.7% (705) | - | ¥29 | ✗ | 2026 | 原库 | 10/8 |
| 38 | 1546320 | [Your Chronicle](https://store.steampowered.com/app/1546320/) | 77.68 | 80.4% (3,186) | 67%(332) ⚠️ | 免费 | ✓ | 2021 | 补齐 | 10/8 |
| 39 | 2843640 | [奇果工坊 (Idle Colony)](https://store.steampowered.com/app/2843640/) | 77.26 | 82.0% (577) | - | ¥26 | ✓ | 2024 | 补齐 | 10/8 |
| 40 | 2238180 | [Idle Dice 2](https://store.steampowered.com/app/2238180/) | 75.73 | 81.0% (358) | - | 免费 | ✗ | 2023 | 原库 | 10/8 |

## 赛道二：短篇主动爽游 / Nodebuster 式增量（评测 ≥100）（28 款）

2–10 小时有明确结局、靠技能树和主动操作提供高密度正反馈的现代短篇增量游戏。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3862670 | [龟龟潜海记 Shelldiver](https://store.steampowered.com/app/3862670/) | 96.17 | 98.7% (18,472) | 98%(6591) | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 2 | 2905170 | [Magic Archery](https://store.steampowered.com/app/2905170/) | 95.15 | 98.3% (8,824) | - | 免费 | ✗ | 2024 | 补齐 | 10/8 |
| 3 | 3370870 | [Berry Bury Berry](https://store.steampowered.com/app/3370870/) | 94.96 | 98.0% (9,975) | - | ¥33 | ✓ | 2026 | 原库 | 10/8 |
| 4 | 3107330 | [Nodebuster](https://store.steampowered.com/app/3107330/) | 94.59 | 97.2% (14,319) | - | ¥15 | ✗ | 2024 | 补齐 | 10/8 |
| 5 | 3361470 | [Digseum](https://store.steampowered.com/app/3361470/) | 94.37 | 97.5% (8,292) | - | ¥15 | ✗ | 2024 | 补齐 | 10/8 |
| 6 | 3372980 | [摩天法师塔 Tower Wizard](https://store.steampowered.com/app/3372980/) | 93.55 | 96.5% (9,436) | - | ¥15 | ✓ | 2025 | 原库 | 10/8 |
| 7 | 3946950 | [Click the Button](https://store.steampowered.com/app/3946950/) | 90.93 | 94.1% (6,159) | - | ¥15 | ✓ | 2026 | 原库 | 10/8 |
| 8 | 3769130 | [Keep on Mining!](https://store.steampowered.com/app/3769130/) | 90.43 | 93.3% (8,605) | 78%(318) ⚠️ | ¥22 | ✓ | 2025 | 补齐 | 10/8 |
| 9 | 4304900 | [ 考古致富:挖出个博物馆](https://store.steampowered.com/app/4304900/) | 90.14 | 95.7% (1,094) | - | ¥29.99 | ✓ | 2026 | 原库 | 10/8 |
| 10 | 1988550 | [To The Core](https://store.steampowered.com/app/1988550/) | 88.89 | 92.1% (5,234) | - | ¥33 | ✗ | 2023 | 补齐 | 10/8 |
| 11 | 5345040 | [Stick A Fork](https://store.steampowered.com/app/5345040/) | 88.88 | 97.8% (267) | - | ¥22 | ✓ | 2026 | 原库 | 10/2 |
| 12 | 2619650 | [魔釜小女巫](https://store.steampowered.com/app/2619650/) | 87.88 | 92.3% (1,774) | - | ¥58 | ✓ | 2025 | 补齐 | 10/8 |
| 13 | 616110 | [SPACEPLAN](https://store.steampowered.com/app/616110/) | 87.43 | 90.9% (3,546) | 93%(433) | ¥15 | ✓ | 2017 | 补齐 | 10/8 |
| 14 | 3503440 | [咖啡星矿工 Astro Prospector](https://store.steampowered.com/app/3503440/) | 87.0 | 90.5% (3,381) | 77%(672) ⚠️ | ¥25 | ✓ | 2025 | 补齐 | 10/8 |
| 15 | 4323290 | [Flippant](https://store.steampowered.com/app/4323290/) | 86.7 | 95.6% (227) | - | ¥15 | ✗ | 2026 | 原库 | 10/7 |
| 16 | 3694480 | [A Game About Feeding A Black Hole](https://store.steampowered.com/app/3694480/) | 85.35 | 88.5% (3,920) | 78%(259) ⚠️ | ¥29 | ✓ | 2025 | 补齐 | 10/8 |
| 17 | 3925760 | [Unfair Flips](https://store.steampowered.com/app/3925760/) | 83.97 | 87.4% (2,837) | - | ¥11 | ✗ | 2025 | 补齐 | 10/8 |
| 18 | 3767740 | [Outhold](https://store.steampowered.com/app/3767740/) | 83.29 | 87.0% (2,155) | - | ¥24.99 | ✓ | 2025 | 补齐 | 10/8 |
| 19 | 4832970 | [What the Buck?!](https://store.steampowered.com/app/4832970/) | 82.85 | 88.8% (516) | - | ¥28 | ✓ | 2026 | 原库 | 10/8 |
| 20 | 3950770 | [More Sushi!](https://store.steampowered.com/app/3950770/) | 80.05 | 87.6% (209) | - | ¥15 | ✗ | 2025 | 原库 | 10/8 |
| 21 | 4448490 | [Planet Harvester: Incremental Odyssey](https://store.steampowered.com/app/4448490/) | 78.68 | 87.7% (114) | - | ¥26 | ✓ | 2026 | 原库 | 10/6 |
| 22 | 4353350 | [Meeple Incremental](https://store.steampowered.com/app/4353350/) | 78.22 | 86.9% (122) | - | ¥26 | ✓ | 2026 | 原库 | 10/8 |
| 23 | 3593780 | [Lumberjacked](https://store.steampowered.com/app/3593780/) | 77.31 | 81.8% (680) | - | ¥22 | ✗ | 2025 | 补齐 | 10/8 |
| 24 | 5340870 | [Underbloom](https://store.steampowered.com/app/5340870/) | 77.15 | 84.7% (157) | - | ¥15 | ✓ | 2026 | 原库 | 10/8 |
| 25 | 4286550 | [Keep on Mining! - Worlds](https://store.steampowered.com/app/4286550/) | 77.1 | 80.1% (2,164) | - | ¥29 | ✓ | 2026 | 原库 | 10/8 |
| 26 | 4456110 | [天体回收公司](https://store.steampowered.com/app/4456110/) | 76.38 | 84.2% (133) | - | ¥24 | ✓ | 2026 | 原库 | 10/8 |
| 27 | 4224500 | [Pupple Pop](https://store.steampowered.com/app/4224500/) | 75.21 | 82.8% (128) | - | ¥22 | ✓ | 2026 | 原库 | 10/8 |
| 28 | 4415120 | [万物皆可嗦](https://store.steampowered.com/app/4415120/) | 75.18 | 82.0% (167) | - | ¥20 | ✓ | 2026 | 原库 | 10/8 |

## 赛道三：可玩的桌面常驻伴侣 / 摸鱼挂件（评测 ≥100）（2 款）

贴在屏幕边角常驻、不打扰日常工作且具备可玩循环的桌面伴侣类游戏（非纯桌宠）。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2666510 | [Rusty's Retirement](https://store.steampowered.com/app/2666510/) | 93.81 | 96.4% (14,497) | 95%(3626) | ¥29 | ✓ | 2024 | 补齐 | 10/8 |
| 2 | 3416070 | [青蛙的空之绿洲](https://store.steampowered.com/app/3416070/) | 91.52 | 95.2% (4,261) | 94%(487) | ¥15 | ✓ | 2025 | 补齐 | 10/8 |

## 观察池：高口碑冷门新游 / 潜力股（评测 <100）（11 款）

全语言好评率 ≥80% 但评测基数不足 100 篇的新作或移植版，单独成池，避免小样本骑在万评经典头上。

| # | AppID | 游戏名 | SteamDB | 全语言口碑 | 简中口碑 | 原价 | 简中 | 年份 | 来源 | 样本(好/差) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5048740 | [西西弗斯放置（Sisyphus Idle）](https://store.steampowered.com/app/5048740/) | 85.42 | 100.0% (59) | - | ¥15 | ✓ | 2026 | 原库 | 10/0 |
| 2 | 4238740 | [The Board is Yours](https://store.steampowered.com/app/4238740/) | 82.12 | 97.6% (41) | - | ¥12.50 | ✓ | 2026 | 原库 | 10/1 |
| 3 | 2460660 | [A Dark Room ®](https://store.steampowered.com/app/2460660/) | 78.61 | 89.7% (68) | - | ¥29 | ✗ | 2023 | 补齐 | 10/7 |
| 4 | 4863540 | [Progress98](https://store.steampowered.com/app/4863540/) | 78.6 | 92.5% (40) | - | ¥18 | ✗ | 2026 | 原库 | 10/3 |
| 5 | 4901860 | [The Big Suck](https://store.steampowered.com/app/4901860/) | 78.55 | 90.7% (54) | - | ¥22 | ✓ | 2026 | 原库 | 10/5 |
| 6 | 5062970 | [增量弹珠天堂](https://store.steampowered.com/app/5062970/) | 77.4 | 95.2% (21) | - | ¥19 | ✓ | 2026 | 原库 | 3/0 |
| 7 | 4320620 | [Delegatory](https://store.steampowered.com/app/4320620/) | 76.34 | 100.0% (11) | - | ¥26 | ✗ | 2026 | 原库 | 8/0 |
| 8 | 4558350 | [Roll with Splonk](https://store.steampowered.com/app/4558350/) | 76.34 | 100.0% (11) | - | ¥19 | ✓ | 2026 | 原库 | 8/0 |
| 9 | 4553780 | [晶灵觉醒](https://store.steampowered.com/app/4553780/) | 73.19 | 92.3% (13) | - | ¥19 | ✓ | 2026 | 原库 | 8/1 |
| 10 | 4994890 | [成为黑洞](https://store.steampowered.com/app/4994890/) | 73.16 | 81.9% (72) | - | ¥19 | ✓ | 2026 | 原库 | 10/5 |
| 11 | 5213660 | [Gundrobe: an Incremental Gun Builder](https://store.steampowered.com/app/5213660/) | 67.93 | 83.3% (12) | - | ¥18 | ✓ | 2026 | 原库 | 7/2 |

## 建议移出「数值增量」专题的误判 / 序章（4 款）

经核查属于试玩序章、纯放置修仙养成或大杂烩养成类，建议移出数值增量主推池。

| AppID | 游戏名 | 全语言口碑 | 移出原因 |
|---|---|---|---|
| 3121470 | [色度零 Chroma Zero](https://store.steampowered.com/app/3121470/) | 95.6%（339 评） | 《色度零 Chroma Zero》经资料包核查实际为第一人称色彩箱庭知识锁解谜游戏，非数值增量游戏 |
| 2399310 | [Lhama Clicker Prologue](https://store.steampowered.com/app/2399310/) | 91.7%（133 评） | 免费序章/试玩版（Lhama Clicker Prologue），非正式完整游戏 |
| 4364930 | [Birb](https://store.steampowered.com/app/4364930/) | 85.1%（691 评） | 《Birb》为进化+地牢+钓鱼+水族馆+多人聊天大杂烩，偏放置养成而非核心数值增量 |
| 4343400 | [挂机修仙](https://store.steampowered.com/app/4343400/) | 86.7%（166 评） | 《挂机修仙》Steam 标签无「增量」，核心为种田炼丹炼器词条养成，应归入放置养成专题 |

## 全语言 80% 以下归档池（34 款，不进入主推）

| AppID | 游戏名 | 全语言口碑 | 简中口碑 | 原价 |
|---|---|---|---|---|
| 1827980 | [Idle Spiral](https://store.steampowered.com/app/1827980/) | 79.6% (2,104) | - | 免费 |
| 2302990 | [Vacuum Warrior - Idle Game](https://store.steampowered.com/app/2302990/) | 79.7% (1,038) | - | 免费 |
| 1371630 | [Incremental Adventures](https://store.steampowered.com/app/1371630/) | 78.0% (888) | - | 免费 |
| 1369470 | [Pincremental](https://store.steampowered.com/app/1369470/) | 76.9% (745) | - | 免费 |
| 4428630 | [My Fire Is Bigger Than Yours](https://store.steampowered.com/app/4428630/) | 77.9% (289) | - | ¥22 |
| 4794170 | [Swarmslam](https://store.steampowered.com/app/4794170/) | 78.9% (90) | - | ¥22 |
| 3552310 | [Synergism](https://store.steampowered.com/app/3552310/) | 75.1% (386) | - | 免费 |
| 1690710 | [增量史诗英雄2 - Incremental Epic Hero 2](https://store.steampowered.com/app/1690710/) | 73.0% (2,101) | - | 免费 |
| 4559050 | [Idle Xanxia](https://store.steampowered.com/app/4559050/) | 77.2% (92) | - | ¥18 |
| 4319660 | [Moon Garden](https://store.steampowered.com/app/4319660/) | 77.2% (79) | - | ¥29 |
| 764030 | [Realm Revolutions](https://store.steampowered.com/app/764030/) | 73.3% (431) | - | 免费 |
| 4429440 | [Void Core](https://store.steampowered.com/app/4429440/) | 79.4% (34) | - | ¥15 |
| 5007580 | [Path of the Incremental Cultivator](https://store.steampowered.com/app/5007580/) | 75.0% (128) | - | 免费 |
| 5097630 | [Swarm Idle](https://store.steampowered.com/app/5097630/) | 76.5% (51) | - | ¥22 |
| 5219900 | [桌面奇点](https://store.steampowered.com/app/5219900/) | 73.5% (83) | - | ¥26 |
| 1690730 | [Incremental Cubes](https://store.steampowered.com/app/1690730/) | 69.6% (1,101) | - | 免费 |
| 3479050 | [舌尖游歌](https://store.steampowered.com/app/3479050/) | 72.3% (101) | - | ¥18 |
| 4355950 | [Clicker Kids](https://store.steampowered.com/app/4355950/) | 71.4% (98) | - | 免费 |
| 393530 | [Insanity Clicker](https://store.steampowered.com/app/393530/) | 67.3% (3,383) | 64% | 免费 |
| 2355250 | [Idle Biceps](https://store.steampowered.com/app/2355250/) | 70.3% (128) | - | ¥18 |
| 4530340 | [点击物理 Physics Clicker](https://store.steampowered.com/app/4530340/) | 76.5% (17) | - | ¥15 |
| 4522510 | [Kill the Lich Idle](https://store.steampowered.com/app/4522510/) | 68.1% (119) | - | 免费 |
| 4632540 | [Fellwood](https://store.steampowered.com/app/4632540/) | 67.5% (114) | - | ¥29 |
| 1516490 | [CompactO - Idle Game](https://store.steampowered.com/app/1516490/) | 67.9% (81) | - | ¥15 |
| 4970630 | [Beellionaire Incremental: Bee Simulator](https://store.steampowered.com/app/4970630/) | 67.6% (68) | - | ¥28 |
| 4616840 | [Desk Space: Idle Spacefleet clicker](https://store.steampowered.com/app/4616840/) | 66.2% (142) | - | ¥22 |
| 3360230 | [Dookie Clicker](https://store.steampowered.com/app/3360230/) | 63.6% (33) | - | 免费 |
| 3187730 | [Clicker Clicker Clicker](https://store.steampowered.com/app/3187730/) | 61.5% (130) | - | ¥15 |
| 4348570 | [Idle Dyson Swarm](https://store.steampowered.com/app/4348570/) | 60.2% (108) | - | 免费 |
| 4529260 | [无尽地下城：放置冒险](https://store.steampowered.com/app/4529260/) | 60.9% (23) | - | ¥22 |
| 4210010 | [增量无限](https://store.steampowered.com/app/4210010/) | 57.8% (180) | - | ¥22 |
| 4386090 | [How To Destroy A City](https://store.steampowered.com/app/4386090/) | 57.7% (111) | - | ¥22 |
| 2402710 | [DPS IDLE 2](https://store.steampowered.com/app/2402710/) | 55.2% (656) | - | 免费 |
| 3993510 | [Project Chromata](https://store.steampowered.com/app/3993510/) | 54.2% (96) | - | 免费 |

## 小黑盒四篇强主题专题选题规划（每篇 10 款，总字数约 2,500–3,500 字）

### 小黑盒专题 1：周末一口气爽完！10 款高口碑短篇主动增量游戏推荐
- 目标受众：想花 2–8 小时体验密集正反馈、有明确结局、不想被无限挂机绑架的盒友

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | 龟龟潜海记 Shelldiver (`3862670`) | A 档（180–280 字） | 98.7% (18,472) | ¥15 | ✓ | [briefs/3862670.md](../briefs/3862670.md) |
| 2 | Nodebuster (`3107330`) | A 档（180–280 字） | 97.2% (14,319) | ¥15 | ✗ | [briefs/3107330.md](../briefs/3107330.md) |
| 3 | Digseum (`3361470`) | A 档（180–280 字） | 97.5% (8,292) | ¥15 | ✗ | [briefs/3361470.md](../briefs/3361470.md) |
| 4 | Berry Bury Berry (`3370870`) | A 档（180–280 字） | 98.0% (9,975) | ¥33 | ✓ | [briefs/3370870.md](../briefs/3370870.md) |
| 5 | 摩天法师塔 Tower Wizard (`3372980`) | A 档（180–280 字） | 96.5% (9,436) | ¥15 | ✓ | [briefs/3372980.md](../briefs/3372980.md) |
| 6 | Magic Archery (`2905170`) | A 档（180–280 字） | 98.3% (8,824) | 免费 | ✗ | [briefs/2905170.md](../briefs/2905170.md) |
| 7 | Keep on Mining! (`3769130`) | A 档（180–280 字） | 93.3% (8,605) | ¥22 | ✓ | [briefs/3769130.md](../briefs/3769130.md) |
| 8 |  考古致富:挖出个博物馆 (`4304900`) | A 档（180–280 字） | 95.7% (1,094) | ¥29.99 | ✓ | [briefs/4304900.md](../briefs/4304900.md) |
| 9 | To The Core (`1988550`) | A 档（180–280 字） | 92.1% (5,234) | ¥33 | ✗ | [briefs/1988550.md](../briefs/1988550.md) |
| 10 | A Game About Feeding A Black Hole (`3694480`) | A 档（180–280 字） | 88.5% (3,920) | ¥29 | ✓ | [briefs/3694480.md](../briefs/3694480.md) |

### 小黑盒专题 2：越玩数字越离谱！10 款耐玩几十到上千小时的硬核增量游戏
- 目标受众：喜欢多层转生、自动化构筑、慢慢看数字量级起飞的长线玩家

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Cookie Clicker (`1454400`) | S 档（280–400 字） | 96.2% (97,523) | ¥22 | ✓ | [briefs/1454400.md](../briefs/1454400.md) |
| 2 | Antimatter Dimensions (`1399720`) | S 档（280–400 字） | 91.6% (5,027) | 免费 | ✗ | [briefs/1399720.md](../briefs/1399720.md) |
| 3 | 糯米团子历代记 (`1473350`) | S 档（280–400 字） | 94.4% (9,965) | ¥28 | ✓ | [briefs/1473350.md](../briefs/1473350.md) |
| 4 | Leaf Blower Revolution - Idle Game (`1468260`) | S 档（280–400 字） | 94.0% (29,278) | 免费 | ✗ | [briefs/1468260.md](../briefs/1468260.md) |
| 5 | Unnamed Space Idle (`2471100`) | S 档（280–400 字） | 91.8% (4,956) | 免费 | ✓ | [briefs/2471100.md](../briefs/2471100.md) |
| 6 | Upload Labs (`3606890`) | S 档（280–400 字） | 91.2% (9,400) | 免费 | ✗ | [briefs/3606890.md](../briefs/3606890.md) |
| 7 | Revolution Idle (`2763740`) | S 档（280–400 字） | 86.3% (13,847) | 免费 | ✓ | [briefs/2763740.md](../briefs/2763740.md) |
| 8 | Magic Research 2 (`2864890`) | S 档（280–400 字） | 92.8% (629) | ¥26 | ✗ | [briefs/2864890.md](../briefs/2864890.md) |
| 9 | Orb of Creation (`1910680`) | S 档（280–400 字） | 83.6% (2,361) | ¥48 | ✗ | [briefs/1910680.md](../briefs/1910680.md) |
| 10 | 矮人吞山 (`4078200`) | S 档（280–400 字） | 82.4% (1,468) | ¥36 | ✓ | [briefs/4078200.md](../briefs/4078200.md) |

### 小黑盒专题 3：零门槛入坑！10 款真正良心的 Steam 免费高分增量游戏
- 目标受众：想先白嫖体验增量乐趣、怕踩逼氪坑的盒友

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Magic Archery (`2905170`) | A 档（180–280 字） | 98.3% (8,824) | 免费 | ✗ | [briefs/2905170.md](../briefs/2905170.md) |
| 2 | Antimatter Dimensions (`1399720`) | S 档（280–400 字） | 91.6% (5,027) | 免费 | ✗ | [briefs/1399720.md](../briefs/1399720.md) |
| 3 | Leaf Blower Revolution - Idle Game (`1468260`) | S 档（280–400 字） | 94.0% (29,278) | 免费 | ✗ | [briefs/1468260.md](../briefs/1468260.md) |
| 4 | NGU IDLE (`1147690`) | S 档（280–400 字） | 95.4% (13,972) | 免费 | ✗ | [briefs/1147690.md](../briefs/1147690.md) |
| 5 | Bitburner (`1812820`) | S 档（280–400 字） | 94.5% (8,221) | 免费 | ✗ | [briefs/1812820.md](../briefs/1812820.md) |
| 6 | Unnamed Space Idle (`2471100`) | S 档（280–400 字） | 91.8% (4,956) | 免费 | ✓ | [briefs/2471100.md](../briefs/2471100.md) |
| 7 | Upload Labs (`3606890`) | S 档（280–400 字） | 91.2% (9,400) | 免费 | ✗ | [briefs/3606890.md](../briefs/3606890.md) |
| 8 | Trimps (`1877960`) | S 档（280–400 字） | 90.2% (1,619) | 免费 | ✗ | [briefs/1877960.md](../briefs/1877960.md) |
| 9 | Revolution Idle (`2763740`) | S 档（280–400 字） | 86.3% (13,847) | 免费 | ✓ | [briefs/2763740.md](../briefs/2763740.md) |
| 10 | Realm Grinder (`610080`) | S 档（280–400 字） | 86.7% (8,079) | 免费 | ✗ | [briefs/610080.md](../briefs/610080.md) |

### 小黑盒专题 4：上班摸鱼不挡屏幕！桌面常驻轻增量 + 2026 冷门潜力新作盘点
- 目标受众：需要贴边挂机不打扰工作的打工人，以及爱淘冷门新作的增量老玩家

| 顺序 | 游戏名 | 建议档位 | 全语言口碑 | 原价 | 简中 | 资料包 |
|---|---|---|---|---|---|---|
| 1 | Rusty's Retirement (`2666510`) | B 档（100–170 字） | 96.4% (14,497) | ¥29 | ✓ | [briefs/2666510.md](../briefs/2666510.md) |
| 2 | 青蛙的空之绿洲 (`3416070`) | B 档（100–170 字） | 95.2% (4,261) | ¥15 | ✓ | [briefs/3416070.md](../briefs/3416070.md) |
| 3 | 西西弗斯放置（Sisyphus Idle） (`5048740`) | B 档（100–170 字） | 100.0% (59) | ¥15 | ✓ | [briefs/5048740.md](../briefs/5048740.md) |
| 4 | Progress98 (`4863540`) | B 档（100–170 字） | 92.5% (40) | ¥18 | ✗ | [briefs/4863540.md](../briefs/4863540.md) |
| 5 | The Board is Yours (`4238740`) | B 档（100–170 字） | 97.6% (41) | ¥12.50 | ✓ | [briefs/4238740.md](../briefs/4238740.md) |
| 6 | Stick A Fork (`5345040`) | A 档（180–280 字） | 97.8% (267) | ¥22 | ✓ | [briefs/5345040.md](../briefs/5345040.md) |
| 7 | The Big Suck (`4901860`) | B 档（100–170 字） | 90.7% (54) | ¥22 | ✓ | [briefs/4901860.md](../briefs/4901860.md) |
| 8 | Flippant (`4323290`) | A 档（180–280 字） | 95.6% (227) | ¥15 | ✗ | [briefs/4323290.md](../briefs/4323290.md) |
| 9 | Unfair Flips (`3925760`) | A 档（180–280 字） | 87.4% (2,837) | ¥11 | ✗ | [briefs/3925760.md](../briefs/3925760.md) |
| 10 | What the Buck?! (`4832970`) | A 档（180–280 字） | 88.8% (516) | ¥28 | ✓ | [briefs/4832970.md](../briefs/4832970.md) |
