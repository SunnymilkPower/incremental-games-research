# 数据硬门禁校验报告（validate_master.py）

- 候选总计：110 款
- 主键重复数：0（目标 = 0）
- URL/AppID 错配数：0（目标 = 0）
- 抓取失败数：0
- 拦截非正式游戏 / Demo / Prologue：1 款
- 缺失必需字段：0 款
- 从旧库 below80 救回的高分游戏（全语言 ≥80%）：3 款
- 简中口碑显著低于全语言（差值 ≤ -10%）：7 款
- 全语言 ≥80% 但评测不足 100 篇（移入冷门观察池）：11 款
- 评论样本异常告警：0 款

## 拦截的 Demo / Prologue / 非游戏（1）

- `{'appid': '2399310', 'name': 'Lhama Clicker Prologue', 'type': 'game'}`

## 从旧库 below80 救回的高分作品（3）

- `{'appid': '346900', 'name': 'AdVenture Capitalist', 'orig_score': 79.0, 'all_pct': 86.7, 'all_total': 68118, 'sc_pct': 78.0}`
- `{'appid': '2763740', 'name': 'Revolution Idle', 'orig_score': 67.0, 'all_pct': 86.3, 'all_total': 13847, 'sc_pct': 67.0}`
- `{'appid': '1891700', 'name': 'Tap Ninja - Idle game', 'orig_score': 75.0, 'all_pct': 85.2, 'all_total': 11286, 'sc_pct': 75.0}`

## 简中口碑分化预警（简中低于全语言 ≥10%）（7）

- `{'appid': '3769130', 'name': 'Keep on Mining!', 'all_pct': 93.3, 'all_total': 8605, 'sc_pct': 78.0, 'sc_total': 318, 'gap': -15.3, 'has_schinese': True}`
- `{'appid': '3503440', 'name': '咖啡星矿工 Astro Prospector', 'all_pct': 90.5, 'all_total': 3381, 'sc_pct': 77.0, 'sc_total': 672, 'gap': -13.5, 'has_schinese': True}`
- `{'appid': '3694480', 'name': 'A Game About Feeding A Black Hole', 'all_pct': 88.5, 'all_total': 3920, 'sc_pct': 78.0, 'sc_total': 259, 'gap': -10.5, 'has_schinese': True}`
- `{'appid': '2763740', 'name': 'Revolution Idle', 'all_pct': 86.3, 'all_total': 13847, 'sc_pct': 67.0, 'sc_total': 485, 'gap': -19.3, 'has_schinese': True}`
- `{'appid': '1891700', 'name': 'Tap Ninja - Idle game', 'all_pct': 85.2, 'all_total': 11286, 'sc_pct': 75.0, 'sc_total': 820, 'gap': -10.2, 'has_schinese': True}`
- `{'appid': '1353300', 'name': '闲置猎手', 'all_pct': 80.7, 'all_total': 13556, 'sc_pct': 60.0, 'sc_total': 445, 'gap': -20.7, 'has_schinese': True}`
- `{'appid': '1546320', 'name': 'Your Chronicle', 'all_pct': 80.4, 'all_total': 3186, 'sc_pct': 67.0, 'sc_total': 332, 'gap': -13.4, 'has_schinese': True}`

## 评测不足 100 篇的高分新作（归入观察池）（11）

- `{'appid': '5048740', 'name': '西西弗斯放置（Sisyphus Idle）', 'all_pct': 100.0, 'all_total': 59}`
- `{'appid': '4238740', 'name': 'The Board is Yours', 'all_pct': 97.6, 'all_total': 41}`
- `{'appid': '2460660', 'name': 'A Dark Room ®', 'all_pct': 89.7, 'all_total': 68}`
- `{'appid': '4863540', 'name': 'Progress98', 'all_pct': 92.5, 'all_total': 40}`
- `{'appid': '4901860', 'name': 'The Big Suck', 'all_pct': 90.7, 'all_total': 54}`
- `{'appid': '5062970', 'name': '增量弹珠天堂', 'all_pct': 95.2, 'all_total': 21}`
- `{'appid': '4320620', 'name': 'Delegatory', 'all_pct': 100.0, 'all_total': 11}`
- `{'appid': '4558350', 'name': 'Roll with Splonk', 'all_pct': 100.0, 'all_total': 11}`
- `{'appid': '4553780', 'name': '晶灵觉醒', 'all_pct': 92.3, 'all_total': 13}`
- `{'appid': '4994890', 'name': '成为黑洞', 'all_pct': 81.9, 'all_total': 72}`
- `{'appid': '5213660', 'name': 'Gundrobe: an Incremental Gun Builder', 'all_pct': 83.3, 'all_total': 12}`

## 抓取失败或缺失字段（0）

- 无

## 评论样本异常告警（0）

- 无
