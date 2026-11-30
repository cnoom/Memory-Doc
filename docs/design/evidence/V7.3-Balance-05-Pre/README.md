# V7.3-Balance-05-Pre evidence

基线：MemoryRouge `88a635b`、Memory-Doc `0daa539`、Memory-Art `79e355c`、Unity `6000.3.27f1`。

## 文件

- `coverage_matrix.md`：正式行为 vs D7/ResourceAware 覆盖。
- `resource_aware_design.md`：ResourceAware v1/v2 权重与商店/成长行为。
- `b05p_resources_v1_compare.json`：ResourceAware v1 vs Control-S（201–300）配对差与 95% CI。
- `b05p-control-score-201-300.md`、`b05p-resource-aware-201-300.md`：M50 正式摘要。
- `b05p-resource-aware-v2-201-220.md`：第二轮校准摘要。
- `balance05_protocol.md`：Balance-05 正式实验协议冻结草案。
- `b05p_experiment_manifest.json`：实验身份、PR、seed、运行配置、SHA256。
- `SHA256SUMS`：本目录校验。

## 原始数据

完整 E2 JSONL、奖励/战斗日志、Unity XML/日志保留在：

`G:\project\memoryrouge-balance-01-evidence\b05pre`

实验脚本在 MemoryRouge `exp/v73-balance-05-pre`（Draft PR #101）。结果只代表 D7 代理，不代表真人。