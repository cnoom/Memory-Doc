# V7.3 A1-1 Unity 专项回归报告

- 日期：2026-11-29
- 候选：`fdb6f8883a7d9024da606c4b32d09fd463d4f965`（tree `e7253d290632981efba12a27973f55a64981138e`）
- 验收 worktree：`G:/project/memoryrouge-a1verify`
- Unity：`6000.3.27f1 (672d562a42a7)`
- 结论：**PASS_WITH_LIMITATIONS**（定向 PlayMode 357/357；过滤门，不等价无过滤全量）

## 1. 编译

| 项 | 结果 |
|---|---|
| Unity batchmode 导入/编译 | 完成，日志无 `error CS`、无 `Compilation failed` |
| 已知警告 | `Assets/GameTests/Battle/RunSaveTests.cs(672,13): warning CS8602`（历史测试警告，非本轮引入） |
| 编译日志 | `logs/playmode-targeted.log`、`logs/editmode-runtime-state-3.log` |

## 2. EditMode

| 项 | 结果 |
|---|---|
| 过滤器 | `MemoryRouge.Tests.RuntimeStateClassificationTests` |
| 发现 / 执行 | 4 / 4 |
| 通过 / 失败 / 跳过 | **4 / 0 / 0** |
| 退出码 | 0 |
| 证据 | `logs/editmode-runtime-state.xml`（SHA-256 `f1a70c5bcb6d7a4abd699ce552b1053cfdc84989daea84e3a8c3d05ecab3e482`）、`logs/editmode-runtime-state-3.log`（`ea3e13a4499d462481d99464b54633700f20b603f045e9d697403ca6acdd096b`） |

## 3. PlayMode 定向回归

命令口径：
```text
Unity.exe -batchmode -projectPath G:\project\memoryrouge-a1verify
  -runTests -testPlatform PlayMode
  -testFilter "MemoryRouge.Tests.Battle.V73ChargeRemovalTests;...;V73InstanceCounterProbeTests"
  -testResults ...\playmode-targeted.xml -logFile ...\playmode-targeted.log
```

| 项 | 结果 |
|---|---|
| 发现 / 执行 | 357 / 357 |
| 通过 / 失败 / 跳过 / 不确定 | **357 / 0 / 0 / 0** |
| 退出码 | 0 |
| 耗时 | 约 1.07s（测试运行） |
| 证据 | `logs/playmode-targeted.xml`（SHA-256 `9a3d20cba433656f4fc0e201cf4fef8d1dd65afdb11a635b3c43f9d172654e55`）、`logs/playmode-targeted.log`（`e03a012c48d19c2916fa98ba2d4cb3038c68b7cd174e2627b6676ad253c7d428`） |

### 分类计数

| 测试类 | 用例数 |
|---|---:|
| V73ChargeRemovalTests | **15** |
| V73MovementAndEventProbeTests | **6** |
| LifecycleCleanupTests（D2） | **30** |
| V73InstanceCounterProbeTests | 9 |
| V73P2BCardTests | 24 |
| V73P2CCardTests | 25 |
| V73P2DCardTests | 38 |
| V73P2ECardTests | 17 |
| V73P2FRelicTests | 18 |
| V73P2GComboTests | 65 |
| V73P2GUpgradeMatrixTests | 4 |
| V73PairSettlementContractTests | 4 |
| V73PreparedQueueProbeTests | 15 |
| V73UpgradeWhitelistTests | 3 |
| RelicV2BatchATests | 25 |
| RelicV2BatchBTests | 19 |
| RelicV2BatchCTests | 20 |
| RelicV2TurnTimingTests | 20 |
| **合计** | **357** |

## 4. 关键断言覆盖

- 蓄步移除 10 卡 + 5 遗物专项：`V73ChargeRemovalTests` 15/15。
- 合法移动/换位/轨迹与事件次序：`V73MovementAndEventProbeTests` M01–M03、E01–E03，6/6。
- D2 生命周期/实例隔离：`LifecycleCleanupTests` 30/30；`RuntimeStateClassificationTests` 4/4。
- 受影响卡牌：`V73P2BCardTests`、`V73P2CCardTests`、`V73P2DCardTests`、`V73P2ECardTests` 全绿。
- 受影响遗物：`RelicV2BatchATests`、`RelicV2BatchBTests`、`RelicV2BatchCTests`、`RelicV2TurnTimingTests`、`V73P2FRelicTests` 全绿。
- 升级矩阵/白名单：`V73P2GUpgradeMatrixTests` 4/4、`V73UpgradeWhitelistTests` 3/3。

## 5. 限制

- 本轮是 **类名过滤门**，不是无过滤全量 PlayMode；项目已知无过滤 BatchMode 卡死未定位，最终验收仍需保留 `PASS_WITH_LIMITATIONS` 说明。
- 未运行 `main` 或 PR #93/#94 的测试；本轮数字只对应 `fdb6f88`。
- 未使用历史通过结果冒充本轮实测；所有数字来自本轮 XML。
- 未执行 D1/D4/D6/D9 专项，因为它们尚未实现。

## 6. 结论

- A1-1 的 Unity 专项回归：**PASS_WITH_LIMITATIONS**。
- 蓄步移除、合法移动、D2 生命周期、受影响卡牌/遗物、升级矩阵专项均无失败。
- 全量回归留待规则集收口阶段；本轮按任务书要求优先定向验证。