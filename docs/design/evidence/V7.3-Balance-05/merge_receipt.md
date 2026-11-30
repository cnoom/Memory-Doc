# B05-A 前置成果收口回执

日期：2026-11-30

## 1. 授权与执行

任务书明确授权合并 PR #98，并归档 Memory-Doc #20/#21/#22；授权关闭 PR #93。已执行，未修改生产游戏数据。

## 2. MemoryRouge

| 项 | 值 |
|---|---|
| 合并前 main | `88a635b`（tree `921f7645`） |
| 漂移提交 | `532a405`（删除已下线 speckit/.specify 工具；生产游戏文件未变） |
| PR #98 head | `ce472e9`（合同 pin 0daa539 / sha 31c195f4…） |
| PR #98 merge commit | `a208b79` |
| 合并后 main | `a208b794b9a38dc1285f4acb3f395a8ba692cbd6` |
| 合并后 tree | `efcc717421b921a085526dd89c445dbfb6dbdd39` |
| 生产游戏文件差异 | `Assets/ProjectSettings/Packages` 相对 88a635b **无差异** |
| 唯一实质变更 | `tools/local_validation/contract.json` + speckit 工具删除 |

本地 main 已 ff-only 同步，工作区干净。

## 3. Memory-Doc

| PR | head | merge commit | 说明 |
|---|---|---|---|
| #20 | `da359cd` | `ca90303` | Balance-03 文档与证据 |
| #21 | `f1d4849` | `0242de5` | Balance-04 文档与证据 |
| #22 | `0e0e8d4` | `6c31119` | Balance-05-Pre 文档、回执、正式协议 |
| 合并后 master | `6c31119eef96928e0d052a955760b3e2b1c5baf8` | — | 三份 PR 独立合并，无重复归档 |

正式设计合同字节未因纯文档合并而变化；固定 pin 0daa539 继续有效。

## 4. PR #93

- 正式拒绝 42/39/15 方案；已关闭，不合并。
- 保存：head `b96d25a`、tree `35fd33be`、归档 tag `archive/pr93-42-39-15`。
- 逐卡矩阵、实验结果、拒绝理由见 Balance-01/03/04 文档。
- 分支 `feat/p3a-chapter-card-pool` 暂保留为实验档案，不删除。

## 5. 实验工装

- #96/#99/#100/#101 保持 open/draft，未合入 main。
- Balance-05 实验分支 `exp/v73-balance-05` 从 main `a208b79` 建立，合并 Balance-05-Pre runner（`3a3b10b`）。
- Hybrid/ResourceAware/v2 等实验策略保留在实验分支，不进入生产。

## 6. 身份锁定

- 正式 main：`a208b79` / tree `efcc7174`。
- 正式 Memory-Doc：`6c31119`。
- 生产游戏数据：与 `88a635b` 等价（无 Assets/ProjectSettings/Packages 差异）。
- Runner：`exp/v73-balance-05`（含 ResourceAware v1，commit 见分支历史）。
- 合同：0daa539 / sha 31c195f4…。

结论：前置成果收口完成；无生产数值修改；无合并冲突；无未解释的 Tree 漂移。