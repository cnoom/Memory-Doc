# RC-C Data / Art Audit Notes

日期：2026-11-30
源：MemoryRouge `a208b79` / tree `efcc7174`；Memory-Art `79e355c`。

## 数据身份

- 卡表总数 103：奖励卡 96（commonPool 68 + scholarReward 28）；baseline 2；starter 2；virus 3。
- 正式遗物 33（RelicV2Definitions 注释与数组一致）。
- 章节累计投放 39 / 78 / 96；增量 39 / 39 / 18。
- 初始牌组打击 6 + 格挡 6。
- 影袭：基础 2×4；升级 2×6；蛮族战士攻击 7；篝火/章节恢复 42%（`floor(MaxHp*42/100)`）。
- 遗忘君王：MaxHp 320；阶段 192/96；攻击 18/21/24；行动条 8/7/6；增生/狂暴/污染。
- `CardPoolVersion=2`（当前存档 payload 已见）。

## 美术

- `ArtKeys.Count=334`；`ArtKeys.cs` 中 334 个路径全部存在（缺失 0）。
- 对 Memory-Art v1 文件校验清单的 352 个运行时图像/字体文件逐文件比对：
  - 334 个在 Unity 中存在且 SHA-256 完全一致；
  - 18 个缺失，均为已裁定退役/无消费资产（seal_pairing、focus_check、check_on/off、训练假人立绘、旧战斗底图、9 个 window_mask、两套 Q01 字体）；
  - 0 个哈希不一致。
- 结论：当前正式 ArtKeys 运行面 334 项完整；缺失项不是运行资源缺口。Memory-Art 迁移清单中“225/368 运行时文件在 Unity”的旧注记与当前 ArtKeys 口径不同，当前实测以 ArtKeys 334/334 为准。

## 截图

- 正式 Player 主菜单（1920×1080）与继续游戏地图：`rc-d/formal-menu6.png`、`rc-d/formal-after-new.png`（继续游戏路径）。
- 诊断 Player 战斗/奖励/交换：`rc-e/battle-sample.png` 等；诊断 Player 身份单独记录。
- 强制诅咒导致的 13/12 牌库超容量是设计行为：`RunSession.GainForcedCurse` 明确允许超出，UI 显示“牌库超出容量（13/12），请选择一张已有的牌与奖励牌交换”；不是容量缺陷。

## UI 待完成

- 需从自然 Run/检查点补齐商店、篝火、事件、卡牌详情、章节切换、Boss 三阶段、胜利/失败结算、存档界面截图。
- 需在 1280×720 再做代表性检查；当前环境为 1920×1080。