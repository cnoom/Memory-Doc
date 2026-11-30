# B05-B Headless/Player 启动门禁评估

结论：**BLOCKED**。未达到启动正式 Balance-05 实验的硬门禁。

## 1. 门禁要求

必须完成 Headless 与真实 Windows Player 的关键生产行为交叉验证：

- 商店购买遗物、金币扣除、遗物实际获得；
- 金币不足拒绝；
- 商店扩容、容量与合法状态；
- 满库奖励替换、已升级卡替换；
- 篝火升级、42% 休息；
- 章节推进 42% 恢复；
- 章节奖励/商店卡池；
- 战斗胜利/失败状态变化；
- 存档状态/异常日志。

不能用直接设置最终状态代替实际行为；不能把无法验证的行为标记为 PASS。

## 2. 现有能力

| 能力 | 现状 | 是否满足门禁 |
|---|---|---|
| 生产 Player 构建 | Balance-02 F5 有 `Builds/PlayerSmoke`（生产树 88a635b；与当前 main 游戏数据等价） | 部分：可启动/战斗烟雾 |
| GUIACC harness | `Assets/GuiAcc/GuiAcceptanceRuntime.cs` 可打开 Shop/Reward 面板并输出业务字段遥测 | **否**：只读面板值，不驱动真实点击，不执行 RunFlow 商店结算 |
| 真实 Player UI 自动驱动 | 无 | **否** |
| 可控检查点/测试存档 | 有部分存档测试；无覆盖商店遗物/扩容/替换/升级的 Player 检查点 | 部分 |
| Headless 机制测试 | RunSession/ShopShelf/Upgrade 等自动化覆盖 | 是（但不等同 Player） |

## 3. 已核对的生产行为

- 商店遗物位：Common/Rare/Epic 价格 95/130/180；`ShopShelf.RelicSlots`；`RunFlow.ApplyShopReceipt` 负责扣金币/加遗物。
- 扩容：`TryExpandLibrary(100+50n)`；`ShopReceipt.Expanded` 结算。
- 满库替换：`AcquireCard(name, replacement)` + `CanAcquire`。
- 升级：`UpgradeCardAt`；升级不可逆。
- 42% 休息/章节恢复：`RestHealAmountFor` / `AdvanceChapter`。
- 商店移除：仅 UI 占位，未接通；不纳入门禁。
- 这些接口在 Headless 测试中可调用，但没有在真实 Player 中通过玩家操作逐项验证。

## 4. 为什么不能标记 PASS

1. GUIACC 是**面板遥测**，不是玩家输入驱动；打开 ShopPanel 并读取 `bought_relics`/`expansion` 字段不等于真实点击购买、扣金币、RunFlow 结算。
2. 没有自动化工具在 Player 中完成“点击遗物→扣金币→遗物栏变化”“满库换牌→牌库/升级状态变化”“篝火升级→牌库变化”的端到端断言。
3. 用 Headless 测试或直接调用 `AcquireRelic/TryExpandLibrary` 替代 Player 行为，会违反任务书“不得使用直接设置最终状态代替关键行为的实际执行”。
4. 当前阶段未授权/未准备新增 UI 自动化平台；不能在门禁上造假。

## 5. 影响

- 正式 Balance-05 实验（Score 1000/M25/M75/M100、Synergy 300、ResourceAware 300、独立 2001–2100）**未启动**。
- 未产生正式实验数据；未修改生产数值。
- B05-C 协议已随 Memory-Doc PR #22 冻结；B05-D 仅完成 20 种子 Headless 冒烟（见 `smoke/`）。
- B05-E/F/G/H/I 未执行；最终结论 BLOCKED。

## 6. 解除阻塞所需

1. 建立真实 Player 的 UI 自动驱动/检查点回放能力（或由所有者提供可复现的 Player 操作证据）。
2. 对每个门禁场景记录操作前状态、合法输入、生产接口、操作后状态、金币/生命/牌库/遗物/升级/存档/异常日志。
3. 至少覆盖：遗物购买+金币扣除、金币不足拒绝、扩容、满库替换、升级牌替换、篝火升级、42% 休息/章节恢复、战斗胜负、章节推进。
4. 完成后再执行 20 种子冒烟 → 分批正式实验。

在门禁解除前，不得把 Balance-05 标记为 PASS 或启动 1000 种子。