# V7.3-Balance-04 evidence

基线：MemoryRouge `88a635b`、Memory-Doc `0daa539`、Memory-Art `79e355c`、Unity `6000.3.27f1`。

## 文件

- `library_replacement_audit.md`：生产牌库/扩容/替换规则 vs D7 代理行为。
- `replacement_analysis.md/json`：score/synergy 逐奖励替换失败归因。
- `b04_formal_comparison.json`：Control-S / Control-Y / Hybrid v2（seed 41–140）配对差与 95% CI。
- `e2-*.md`：三组正式运行摘要。
- `b04-hybrid-*.md`：Hybrid v1/v2 开发校准摘要。
- `b04_economy.json`：金币、购卡、商店、升级、扩容画像。
- `b04_card_pick_rates.json`：卡牌报价/选择率。
- `b04_enemy_profile.json`：自然 Run 各敌人难度画像。
- `runaway_audit.md`：8 张潜在失控卡审计。
- `relic-summary.json`、`relic-battles.jsonl`、`relic-decks.json`：33 遗物受控增量。
- `pressure-summary.json`、`pressure-battles.jsonl`、`pressure-decks.json`：二/三章敌人受控压力。
- `b04_experiment_manifest.json`：实验身份、seed 划分、运行配置、SHA256。
- `SHA256SUMS`：本目录校验。

## 原始数据

完整 E2 JSONL、奖励/战斗日志、Unity XML/日志与运行环境保留在：

`G:\project\memoryrouge-balance-01-evidence\b04`

实验脚本位于 MemoryRouge `exp/v73-balance-04`（Draft PR #100）。所有结果只代表 D7 自动化代理，不代表真人；受控牌组不代表自然 Run 可获得性。