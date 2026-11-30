# V7.3-Balance-03 evidence

基线：MemoryRouge `88a635b`（tree `921f7645`）、Memory-Doc `0daa539`（tree `1f3b5aa0`）、Unity `6000.3.27f1`。

## 文件

- `b03_card_matrix.csv/json`：96 卡构筑职责矩阵（D7 冻结轴 + B03 诊断轴）。
- `b03_relic_matrix.csv/json`：33 遗物协同矩阵。
- `b03_pool_axes.csv`：各章累计轴/职责统计。
- `b03_pool_current.json`：正式 39/39/18 投放清单。
- `b03_candidates.json`、`b03_candidate_changes.csv`、`pool-candidate-a/b/c.json`：三套候选定义与逐卡变更。
- `b03_paired_comparisons.json`：全部候选配对差与 95% bootstrap CI。
- `b03_axis_metrics.json/md`：定向构筑轴启动/成型。
- `e1-*.md`：E1 结构模拟摘要（全胜/全知，机会分析）。
- `e2-*.md`：E2 真实战斗摘要（M50，100 配对种子；C 独立种子 1001–1100）。
- `buildpair-summary.md`、`buildpair.jsonl`：受控构筑价值验证（120 场）。
- `b03_experiment_manifest.json`：实验身份、指纹、pool SHA256、种子范围。
- `verify-local-receipt.json`：PortableGit 2.56.1 隔离环境下的 `verify_local run` 回执。
- `SHA256SUMS`：本目录文件校验。

## 原始数据

完整 E1/E2 JSONL、Unity XML/日志、奖励/战斗原始记录与脚本运行环境保留在：

`G:\project\memoryrouge-balance-01-evidence\b03`

实验脚本位于 MemoryRouge `exp/v73-balance-03`（Draft PR）。所有结果只代表 D7 自动化代理，不代表真人表现；受控牌组不代表自然 Run 可获得性。