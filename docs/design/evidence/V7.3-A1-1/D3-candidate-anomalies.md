# V7.3 D3 candidate upgrade matrix and anomaly list

- Candidate: `fdb6f88` (tree `e7253d2`)
- Rule: current x1.5 output as initial candidate; production x1.5 runtime rule not retained.
- All values are `NOT_OWNER_APPROVED`; this round only generates candidates and anomalies, no D3 code.

## Counts

| Status | Count |
|---|---:|
| total | 96 |
| candidate | 42 |
| baseEffectChanged | 19 |
| textOnlyChanged | 30 |
| contractDiff | 3 |
| blocked | 1 |
| notUpgradable | 1 |

## Anomalies

| ID | Name | Status | Note |
|---|---|---|---|
| S03 | 初勘 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S15 | 页角 | CONTRACT_DIFF_PENDING | Contract: 7 block, each flipback +2 growth, max 2. Growth coefficient is not upgraded. Current candidate: +1 max 2. No upgrade value change; behavior/lifecycle changes in A1-3. |
| S21 | 息笔 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| N07 | 皮甲 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| N09 | 稳步 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X18 | 毒刺 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X31 | 挪页 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X33 | 藏锋 | CONTRACT_DIFF_PENDING | Contract: 6 block, +2 once if ever flipped back. Current candidate: 7 block, +4. Regenerate base/fixed values after A1-3. |
| X34 | 移页签 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X35 | 错位刃 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X38 | 影袭 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X39 | 脚印 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X40 | 飞墨 | CONTRACT_DIFF_PENDING | Contract: 6 block, every real flipback +1 poison, max 2 per instance per battle. Current candidate: first flipback only. Value 1 -> 2 candidate retained; frequency changes in A1-3. |
| X51 | 旧识 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X53 | 脉络 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S04 | 探卷 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S10 | 夹页 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S13 | 近注 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| S29 | 整理 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| N10 | 应急护符 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| N16 | 磨砺 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| N17 | 试锋 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| N19 | 盾击 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X03 | 磨锋纹 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X04 | 逆握 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X11 | 沉红 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X12 | 撕裂 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X14 | 伤痕反制 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X15 | 鲜红涂刃 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X19 | 缓毒 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X21 | 毒发 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X32 | 游刃 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X36 | 排阵 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X37 | 穿书 | BLOCKED_D1_D4 | Contract: 6 block, instance ever flipped back -> next direct attack gains one extra 3-damage segment. Current candidate: 7 block, pair-level +8 first segment. Do not implement before D1/D4. |
| X42 | 流影 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X47 | 刃甲 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X49 | 反制 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X54 | 追注 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X57 | 号令 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X58 | 燃志 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| S05 | 草稿 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| S06 | 长夜编目 | NOT_UPGRADABLE | No authorized fixed numeric slot; keep non-upgradable. |
| S09 | 订正 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| S11 | 校对 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S18 | 连环索引 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| S27 | 续写 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X08 | 千刃 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X13 | 血祭 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X16 | 血潮 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X23 | 腐蚀环 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X41 | 追影 | BASE_EFFECT_CHANGED | Base effects/entries differ from A0; current candidate values are generated from the latest base and need owner review. |
| X43 | 迷踪 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X44 | 随风成阵 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
| X56 | 构篇 | TEXT_ONLY_CHANGED | Only description/rarity differs from A0; upgrade slots unchanged, review card text consistency. |
