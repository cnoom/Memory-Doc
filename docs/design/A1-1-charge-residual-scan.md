# V7.3 A1-1 蓄步残留扫描报告

- 日期：2026-11-29
- 候选：`fdb6f8883a7d9024da606c4b32d09fd463d4f965`（tree `e7253d290632981efba12a27973f55a64981138e`）
- 验收 worktree：`G:/project/memoryrouge-a1verify`
- 结论：**PASS（生产面 0 残留）**；测试面仅保留 18 行历史注释/测试名/断言文案，不影响运行与编译。

## 1. 扫描口径

搜索词：`PendingSteps`、`LockedSteps`、`HasMovedThisBattle`、`蓄步`、`movementCharge`、`moveCharge`。

| 范围 | 命中 | 判定 |
|---|---:|---|
| `Assets/Game`（Runtime / UI / Battle / Run / Events） | **0** | 生产面无残留 |
| `Assets/StreamingAssets`（卡表、文本表） | **0** | 卡面/配置无「蓄步」文案 |
| `Assets/Editor`（构建/编辑器工具） | **0** | 无旧字段依赖 |
| `Assets/Game/SaveDataV1.cs`、`SaveDataV2.cs`、`Run/RunSaveMapping.cs` | **0** | 存档不含蓄步字段；A1-1 不触发 Schema 变更 |
| `Assets/Game/Battle/Events`（事件与载荷） | **0** | `CardMoved` 只表达实际位移，无蓄步语义 |
| `tools/guiacc`（战斗遥测） | **0** | GUIACC 协议不暴露蓄步 |
| `Assets/GameTests` | 18 行 / 9 文件 | 注释、测试名、断言文案；无生产符号引用 |
| `docs` | 39 行 | 历史文档，按任务书不计为生产残留 |

精确生产符号扫描：

```text
rg -n "PendingSteps|LockedSteps|HasMovedThisBattle" Assets/Game Assets/StreamingAssets Assets/Editor
→ 0 hits
```

测试面仅两处注释提到 `PendingSteps`：

- `Assets/GameTests/Battle/RelicV2TurnTimingTests.cs:15`（观测口径注释）
- `Assets/GameTests/Battle/V73MovementAndEventProbeTests.cs:13`（说明「手工改 PendingSteps」不产生位移记账，字段本身已不存在）

## 2. 卡面与 UI

- `Assets/StreamingAssets/Tables/cards.json`：`蓄步` **0 命中**；9 条旧蓄步描述已全部改写。
- `Assets/Game/UI`：`蓄步` **0 命中**。
- `Assets/Game/Battle/Events/BattlePayloads.cs`：`V6MovedPayload` 仅含 `from/to/isSwap/reason`，无蓄步字段。
- `Assets/Game/Battle/Events/BattleEventKind.cs`：`CardMoved` 注释为「只在实际位移后发射（RecordMovedCards 登记实际变格）」，无蓄步语义。

## 3. 合法移动/换位/轨迹保留

| 机制 | 证据 | 状态 |
|---|---|---|
| 真实位移登记 | `BattleSession.RecordMovedCards`（`BattleSession.cs:832`） | 保留 |
| 位移遗物账本 | `RelicV2TrackDisplacedCard`（`BattleSession.cs:839`） | 保留 |
| 位移调用点 | `BattleSession.cs:875, 1210, 1245, 1371, 1475` | 保留 |
| 真实移动无蓄步 | `V73MovementAndEventProbeTests.M01` | 覆盖 |
| 双生骰真实翻开 | `V73MovementAndEventProbeTests.M02/M03` | 覆盖 |
| 事件次序 | `V73MovementAndEventProbeTests.E01-E03` | 覆盖 |

## 4. 受影响遗物（8 件效果改写 + 2 件保留）

| 遗物 | 当前行为 | 蓄步依赖 |
|---|---|---|
| R24 旧页徽章 | 每玩家回合首次手动翻开曾翻回牌 +1 独立附伤 | 无；按 `flipback` 计数（频率差异属 A1-3） |
| R25 稳定锚 | 完整敌回合结束、下一玩家回合产盾前 +2 护甲 | 无 |
| R32 叠页行军旗 | 每场实际消耗前 2 个整对各 +1 力量 | 无 |
| B02 混沌核心 | 敌行动后合法随机交换相邻背面牌；前 2 次各 +1 力量 | 无 |
| R04 双生骰 | 每场首次真实翻开两种不同身份 +4 格挡 | 无 |
| R10 旧扣环 | 每玩家回合首次技能牌配对 +2 格挡 | 无 |
| R23 折返齿轮 | 每场首次成功配对且任一实例曾翻回 +1 力量 | 无 |
| R28 沿迹罗盘 | 每玩家回合首次成功配对且任一实例曾翻回 +4 格挡 +2 附伤 | 无 |
| R18 思维导图 | 敌方位置效果移动背面牌后挂起 +4 格挡 | 保留真实位移语义 |
| R05 笔记本 | 每玩家回合首次翻开翻回实例 +3 格挡 | 保留真实回访语义 |

## 5. 结论与剩余清理

- 生产代码、卡表、UI、存档、事件载荷、遥测：**0 蓄步残留**。
- 测试面 18 行历史文案：可选的 A1-1 清理项；不阻塞编译、运行或验收。
- 本轮不删除测试注释，以免扩大改动范围；如需清理，建议在 A1-3/文档收口时一次性处理。
- 未发现需要修改 `CardMoved`、`RecordMovedCards` 或遗物位移账本的回归。

## 6. 证据

- 扫描命令与输出已记录在 `G:/project/a1-audit-work/out/a1-1/logs/` 同目录的验收日志中。
- 关键源码位置：
  - `Assets/Game/Battle/Core/BattleSession.cs:832, 839, 875, 1210, 1245, 1371, 1475`
  - `Assets/Game/Battle/Events/BattlePayloads.cs:260-270`
  - `Assets/Game/Battle/Events/BattleEventKind.cs:98-100`
  - `Assets/GameTests/Battle/V73MovementAndEventProbeTests.cs`
  - `Assets/GameTests/Battle/V73ChargeRemovalTests.cs`