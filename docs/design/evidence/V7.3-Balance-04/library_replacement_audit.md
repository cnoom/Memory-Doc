# B04-B1 生产牌库与替换规则审计

基线：MemoryRouge `88a635b`。代码位置为 `Assets/Game/Run/...`。

## 1. 实际生产规则

| 规则 | 实现 | 说明 |
|---|---|---|
| 初始容量 | `RunSession.StartingLibraryCapacity = 12` | 起始牌库 12 张（打击 6/格挡 6） |
| 容量可增长 | `RunSession.TryExpandLibrary(price)` | 容量 +1、`LibraryExpansions` +1；容量上限 int.MaxValue |
| 扩容价格 | `ShopShelf.ExpansionPriceFor(n) = 100 + 50n` | 第一次 100 金币，第二次 150，依此类推 |
| 扩容入口 | 商店 `RunFlow.ApplyShopReceipt`；事件 `EventEngine` ExpandLibrary | 商店与事件都能扩容 |
| 满库获得卡 | `AcquireCard(name, replacement)`；`CanAcquire` 要求 replacement 合法 | 必须换出一张；不可换出诅咒 |
| 主动跳过奖励 | UI/ runner 可返回空选择 | 无惩罚、无补偿 |
| 升级卡可被替换 | `CanAcquire` 不检查 Upgraded | 替换后升级信息丢失 |
| 同名重复 | 允许，无全局同名上限 | 同名卡各自独立实例 |
| 商店卡价 | Common 45 / Rare 60 / Epic 75 | `ShopShelf.CardPriceOf` |
| 商店移除服务 | `ShopPanel` 有 Removal UI，但 `ShopReceipt` 没有移除结算字段 | 当前实际移除只在事件 `EventEngine.RemoveCardAt` |
| 强制诅咒 | `GainForcedCurse` 直接 Add | 牌库可超过容量，UI 显示“牌库超出容量” |
| 牌库与战斗 | `RunFlow.RebuildLibrary` 从当前牌库生成战斗牌组 | 容量影响每场可用的总牌数 |

## 2. 玩家可选择的行为

- 满库奖励：换出一张、或跳过。
- 商店：买卡（满库时换出）、买遗物、扩容、离开。
- 篝火：休息（42% MaxHp）或升级一张。
- 事件：按选项结算，包括获得卡、复制、升级、扩容、移除、金币/生命变化。

## 3. 自动化代理实际采用的规则（D7 score/synergy）

| 行为 | D7 实现 | 与生产规则的差异 |
|---|---|---|
| 商店扩容 | `RunShop` 未调用 `TryExpandLibrary` | **完全不用扩容**；Balance-03 Control 100 Run 扩容 0 次，最终平均金币 204 |
| 满库买卡 | 仅当 `CardScore > 被换出牌 CardValue` | 不使用协同/缺失职责；升级牌按 1.5 倍估值 |
| 奖励换牌 | 仅当 `PolicyScore > worst` | score 模式只看即时战力；synergy 模式看标签协同但无生存/关键组件保护 |
| 保护规则 | 只保护 `格挡` 数量 ≤4 | 不保护防御收益牌、关键启动/兑现牌、升级牌 |
| 移除服务 | 不使用 | 生产仅事件可移除 |
| 篝火 | HP>65% 升级，否则休息 | 不使用 Hybrid 的构筑价值判断 |

## 4. Balance-03 Control 实测

- 100 Run 中 `libraryExpansions = 0`；最终金币平均 204，第一次扩容仅需 100。
- 二章：207 次“可补齐缺失职责”的报价，仅 14 次选择补齐（6.76%）；147 次在满库时跳过；225 次满库跳过。
- 二章：53 次报价包含同名重复，40 次选择重复（75%）。
- 三章：106 次核心补齐报价，5 次选择（4.72%）；107 次满库跳过。
- 一章：320 次核心补齐报价，75 次选择（23.44%）。

## 5. 审计结论

1. 生产规则并不存在“12 张硬上限”：容量可通过商店/事件增长，只是需要金币。
2. Balance-03 的“12/12 始终满库”是**代理行为**，不是生产规则；代理从不扩容，也不主动为关键组件换牌。
3. 第二章核心补齐转换率低的直接原因包括：
   - 代理不识别缺失职责（score 模式）；
   - 满库时替换阈值只看即时战力；
   - 代理不用扩容，无法同时保留防御与新增构筑组件；
   - 代理不用移除服务（事件除外）。
4. 因此，必须先用 Hybrid 代理复测，才能区分“生产牌库容量问题”与“旧代理策略问题”。