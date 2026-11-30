# V7.3 A1-1 固定候选身份记录

- 日期：2026-11-29
- 任务：A1-1 蓄步移除采纳验收
- 结论：固定候选 `fdb6f88` 可复用；本轮不改生产代码。

## 1. 仓库与候选

| 项 | 值 |
|---|---|
| 仓库 | `cnoom/MemoryRouge`（私有） |
| 主工作区 | `G:/project/memoryrouge`（`main@bb9628c`，干净） |
| 候选分支 | `origin/p3b/d2-a-lifetime-declarations` |
| 候选 SHA | `fdb6f8883a7d9024da606c4b32d09fd463d4f965` |
| 候选 tree | `e7253d290632981efba12a27973f55a64981138e` |
| 候选提交时间 | 2026-11-29 10:04:36 +0800 |
| 候选提交标题 | `docs(battle): D2-f lifecycle comment cleanup` |
| 验收 worktree | `G:/project/memoryrouge-a1verify`（detached HEAD） |
| worktree 状态 | `git status --short` 为空；无生产代码变更、无未提交文件 |
| 与 main 关系 | `main` 是候选祖先；`0 behind / 35 ahead` |

## 2. 关键复用提交

| 提交 | 标题 | 作用 |
|---|---|---|
| `c87ace730cd0f8ef331994778ada4f0190c8b6d6` | `feat(v73-c4): remove charge steps and replace charge-dependent cards/relics` | 删除 `PendingSteps/LockedSteps/HasMovedThisBattle`，改写 9 张蓄步牌、6 张移动牌、10 件受影响遗物，新增 `V73ChargeRemovalTests`，删除 `V6StepsTests` 与旧 `ResonanceAttacher` |
| `0436706` | `refactor(v73-p2h2): delete dead effect primitives and mechanism shells` | 清理废弃原语 |
| D2-a～D2-f（`eb4c101`、`437def1`、`331d0f5`、`d342174`、`fdb6f88` 等） | D2 生命周期与验收 | 为实例级状态/清理提供基础 |

`c87ace7` 为 `fdb6f88` 祖先，且不在 `main`。

## 3. 内容哈希与工具链

| 项 | 值 |
|---|---|
| `Assets/StreamingAssets/Tables/cards.json` SHA-256 | `0cfb5b1b4ef65f4dfe108799157fd331c625858193bc655f6d5398a375d82468` |
| `Packages/packages-lock.json` SHA-256 | `31e1ef6b0c043efc69bba0ede6d20b3a50ce40f2c811ea0e0de0190a471d1e75`（与 main 相同） |
| Unity | `6000.3.27f1 (672d562a42a7)` |
| 依赖 | `Packages/packages-lock.json` 未漂移；WFUnity 锁定版本未升级 |

## 4. 已知候选差异（不得宣称已冻结 A1）

- 起始牌打击/格挡仍为 `5/5`；Q2 正式 A1 基线要求 `6/6`。
- `稳步` 稀有度为 `Rare`；Q3 要求 A1 恢复 `Common`。
- `流影` 稀有度为 `Common`；Q3 要求 A1 恢复 `Rare`。
- 12+4 仍有 5 处 A1-3 效果差异（藏锋、穿书、飞墨、页角、R24）。
- D9 仍为 Schema 2；D1/D4/D6 缺口未收口。
- 这些差异在 A1-1 中只做标注，不在本轮修改。

## 5. 结论

- A1-1 的代码基线固定为 `fdb6f88`；验收 worktree 为 `memoryrouge-a1verify`。
- 本轮无生产代码变更，验收证据只读生成。
- 候选不是冻结后的正式 A1；正式 A1 需在后续批次完成数据 delta 与合同收口后生成新 SHA。