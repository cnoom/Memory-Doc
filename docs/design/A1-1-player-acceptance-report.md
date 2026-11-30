# V7.3 A1-1 Player 构建与验收报告

- 日期：2026-11-29
- 候选：`fdb6f8883a7d9024da606c4b32d09fd463d4f965`
- Unity：`6000.3.27f1 (672d562a42a7)`
- 结论：**PASS_WITH_LIMITATIONS**（构建/菜单/新局/翻牌/配对/合法移动均实机验证；代表性卡牌/遗物矩阵未逐项在 Player 中驱动）

## 1. 构建

| 构建 | 路径 | exe SHA-256 | 说明 |
|---|---|---|---|
| 纯候选 Player | `Builds/PlayerPure/MemoryRouge.exe` | `f083b0e879a9298cdcf9933a8f3b4f2b013e13f7d3e51221fc0d756b79e28807` | 无 `Assembly-CSharp.dll`，无 GUIACC 探针 |
| GUIACC 验收 Player | `Builds/PlayerSmoke/MemoryRouge.exe` | `f083b0e879a9298cdcf9933a8f3b4f2b013e13f7d3e51221fc0d756b79e28807` | 同候选 + dev-only `Assets/GuiAcc` 探针；`Assembly-CSharp.dll` 35,328 bytes |

- exe 哈希相同是因为 Player 主程序为启动桩，游戏逻辑在 `MemoryRouge_Data/Managed`；GUIACC 构建额外生成 `Assembly-CSharp.dll`，纯构建没有该文件。
- GUIACC 探针为开发验收件，构建后已从 worktree 删除，未进入生产代码；为适配候选 API，探针仅在本地把 `ShopShelf.Generate(...)` 补了 `chapter=1` 参数。
- 构建日志：`logs/player-build.log`（纯候选，SHA-256 `5c4cdecf3708d3ee5e987fad67bcfa37a0663d334317081d63526d2f78c385ba`）、`logs/player-build-guiacc-2.log`（GUIACC，SHA-256 `e98762e17d323e51fab3d84c4bb657432530cc63268f2c0c90683b979c7e2326`）。
- 两次构建均 `[PlayerBuildTools] BUILD_OK`，无 `error CS`。

## 2. 纯候选 Player 冒烟

命令：`tools/run-player-smoke.ps1 -TimeoutSeconds 180`

| 项 | 结果 |
|---|---|
| 进程退出码 | 0 |
| MENU_REACHED | True |
| SMOKE_OK | True |
| FAIL_MARKER | False |
| 意外错误行 | 0 |
| 结论 | **SMOKE_PASS** |
| 证据 | `logs/player-smoke.log`（SHA-256 `d8a78872385b34d8652aed4231228a4e1508660d6cab3dd6f4c14b4b72c2e669`） |

## 3. GUIACC realboot 实机流程

环境：
- `MEMORYROUGE_EXE=G:\project\memoryrouge-a1verify\Builds\PlayerSmoke\MemoryRouge.exe`
- `MEMORYROUGE_ROOT=G:\project\memoryrouge-a1verify`
- `GUIACC_DIR=G:\project\a1-audit-work\out\a1-1\guiacc`
- `spec.json = {"mode":"realboot","caseId":"a1-1-realboot"}`

结果：

| 项 | 结果 |
|---|---|
| 主菜单 | 观测到「新游戏 / 继续游戏 / 设置 / 退出游戏」按钮 |
| 新游戏 | 进入一章地图；`hp=60/60 gold=50 lib=12/12` |
| 节点选择 | 进入 `Battle:barbarian` |
| 战斗输入 | 46 次翻牌、1 次成功配对、8 次敌方行动；HP 60→0，战败 |
| 事件遥测 | `pair_events.jsonl` 共 1,112 行（含 TelemetryReady/Heartbeat/CardFlip/CardFlipBack/Step* 事件），会话/序列完整 |
| 错误 | `Player.log` 无 `Exception`/`Error` 命中；无崩溃 |
| 后续 | 战败后自动进入「再来一局」并开始第二场战斗；本轮在第二场开始后主动停止 |

说明：realboot 的 AI 策略首战未获胜；本轮验收目标是输入/配对/移动与稳定性，不以通关为通过条件。

## 4. GUIACC 移动验收

环境：`spec.json = {"mode":"battle","caseId":"a1-1-move","deck":["挪页"×8],"enemy":"goblin","hp":60,"seed":12345}`

结果：

| 步骤 | 观测 |
|---|---|
| 战斗进入 | `panelvals.battle` 存在，`can=1`，`preview=0` |
| 配对 | 翻两张「挪页」于 (0,0)/(0,1)，成功配对，两张离场 |
| 移动选择 | `move=1`；UI 显示「移动 1/2 · 选择带「起」标记的卡牌」；按钮含 `SkipButton` |
| 源选择 | 点击 (0,2) 的「起」标记背面牌，`move` 保持 1 |
| 目标 | 点击 (0,1) 无变化；点击 (0,3) 后 `move=0`，盘面占用变化，移动结算完成 |
| 结果 | `moved_to=(0,3)`，`changed=true`，`final_move=0` |
| 错误 | 无异常/崩溃 |
| 证据 | `guiacc/evidence/a1-1-move3-01-after-pair.bmp`、`a1-1-move3-02-source.bmp`、`a1-1-move3-03-dest-0-3.bmp/.jpg`、`a1-1-move3-04-final.bmp`；`runner.log` 中 `[A1-1-MOVE3] RESULT` |

判读：
- 合法移动选择与结算在 Player 中实际发生；移动完成后 UI 的「移动 1/2」提示消失，`move` 归零。
- 移动前后盘面占用变化，符合「真实位移」而非蓄步计数。
- 未出现蓄步 UI/文案；GUIACC 遥测无 `PendingSteps/LockedSteps/HasMovedThisBattle/蓄步` 字段（全目录 0 命中）。

## 5. 存档隔离

- 验收前 `%LOCALAPPDATA%Low\DefaultCompany\MemoryRouge\Saves` 不存在既有 `main.save`，未覆盖用户存档。
- realboot 生成的 `main.save` 已归档到 `guiacc/save-archive/main.save`，并从默认存档目录移除。
- Player 日志归档：`logs/player-guiacc.log`。
- GUIACC battle 模式的内部存档在 `GUIACC_DIR/save` 下，与 realboot 隔离。

## 6. 限制

- realboot 首战由 AI 策略战败，未完成整局/多章流程；本轮不以通关为验收条件。
- 代表性 12 卡 + 4 遗物未逐项在 Player 中驱动；其行为由 PlayMode 357/357 专项覆盖（见 `A1-1-unity-regression-report.md`）。
- GUIACC 构建包含 dev-only 探针，不是生产发布构建；生产代码（`Assets/Game`、`Assets/StreamingAssets`）在构建前后无变更。
- 未测试 1920×1080 之外的分辨率；本轮按 1920×1080 运行。
- 未执行 D1/D4/D6/D9 相关 Player 场景，因为它们尚未实现。

## 7. 结论

- Player 构建、启动、主菜单、新游戏、翻牌/翻回/配对、合法移动与移动结算：**实机通过**。
- 无崩溃、无异常日志、无蓄步残留/遥测。
- 综合判定：**PASS_WITH_LIMITATIONS**（限制见 §6）。