# RC-D Build Notes

日期：2026-11-30

## 正式 Player

- 源：MemoryRouge main `a208b79` / tree `efcc7174`，独立 worktree `G:/project/memoryrouge-v73-rc`，独立 Library。
- 构建入口：`MemoryRouge.EditorTools.PlayerBuildTools.BuildAll`（Addressables + Windows x64 Mono，Boot 场景）。
- 构建结果：`BUILD_OK`，`BUILD_EXIT=0`。
- 试玩包位置：`G:/project/releases/MemoryRouge-V7.3-RC1/Player`。
- 文件数：225；总字节：419,849,346（约 401 MiB，已排除 `MemoryRouge_BurstDebugInformation_DoNotShip`）。
- 关键身份：
  - `MemoryRouge.exe` SHA256 `f083b0e879a9298cdcf9933a8f3b4f2b013e13f7d3e51221fc0d756b79e28807`（通用启动器，避免单独作为构建身份）。
  - `MemoryRouge_Data/Managed/MemoryRouge.Game.dll` SHA256 `5217d7f3e9419a52721cb51c001f4336801a3c8db8105b4786f60e4da1b818b6`。
  - `MemoryRouge_Data/Managed/MemoryRouge.Game.Battle.dll` SHA256 `f143a73a76a2e079d28c84de6e9ca0ee5a36960809d577bc44c6d4c06b6a788a`。
  - `UnityPlayer.dll` SHA256 `baad0ccef88aabf544e14b6a576d718f46d24abe6ed550469436862a7d56f3f0`。
- 禁用字符串扫描：`GuiAcceptanceRuntime`、`RcPerfProbe`、`D7E1Runner`、`ResourceAware`、`MR_BALANCE_POOL`、`HybridScore` 在正式程序集中计数均为 0。
- 启动/主菜单冒烟：`SMOKE_PASS`（MENU_REACHED=True、SMOKE_OK=True、0 unexpected error lines）。

## 诊断 Player

- 目的：仅用于 GUIACC 遥测、UI 截图、自然 Run 和性能帧时间；不是发行产物。
- 在 RC worktree 临时加入 `Assets/GuiAcc/GuiAcceptanceRuntime.cs`（修正 `ShopShelf.Generate(..., chapter)` API 兼容）与 `RcPerfProbe.cs`，构建后已删除。
- 诊断构建位置：`G:/project/memoryrouge-v73-rc-evidence/rc-d/diagnostic/Player`。
- `Assembly-CSharp.dll` 含 `GuiAcceptanceRuntime` 4 次、`RcPerfProbe` 1 次；正式构建无 `Assembly-CSharp.dll`，正式程序集扫描均为 0。两者身份分开记录。
- 诊断构建也覆盖了同一 `Builds/PlayerSmoke` 目录，但正式产物已在覆盖前复制到 releases；两者不混用。

## 构建时 Unity 自动设置漂移

Unity 首次构建自动写入：
- `Assets/Settings/UniversalRP.asset`（shader prefilter 值）；
- `Assets/Settings/UniversalRenderPipelineGlobalSettings.asset`；
- `ProjectSettings/ProjectSettings.asset`（Standalone 增加 `SENTIS_ANALYTICS_ENABLED`）；
- `Assets/AddressableAssetsData/ProfileDataSourceSettings.asset`（新生成）。

已在构建后从工作区还原/删除，差异保存在 `build_settings_drift.diff`、`build_settings_drift2.diff`、`diagnostic_settings_drift.diff`。正式 main 未被修改；正式构建产物包含 Unity 自动写入的构建期设置，但不包含任何生产数值/卡牌/敌人改动。

## 说明

- `MemoryRouge.exe` 与历史诊断构建相同是正常的：EXE 只是启动器；构建身份应以 `MemoryRouge.Game.dll` / `MemoryRouge.Game.Battle.dll` / Addressables 内容与完整清单为准。
- 正式 Player 不含 GUIACC 遥测；自然 Run/截图使用诊断 Player，并单独标记，不冒充正式试玩包。