# V7.3 A1-1 D1 下一阶段实施准备状态

- 日期：2026-11-29
- 状态：**READY（待所有者 D1 实施授权）**
- 依据：`V7.3-P3B-D1-准备态实施拆分.md`（OWNER_CONFIRMED）、A1-0 审计、候选 `fdb6f88` 源码核对

## 1. 合同与拆分

- D1 正式裁决已冻结，拆分 B1-D1-a～g 已存在：
  - a 数据模型：`PreparationKey`（SourceKind/SourceId/EffectSlotId/TargetWindow）、`PreparedEffect`、`PreparationRegistry`
  - b 事件接线：`NextPlayerAttackPair`、`NextEnemyDirectHit`、`NextPlayerPairResolved` 三窗口
  - c 卡牌迁移：夹页/穿书/号令/伤痕反制/鲜红涂刃/反制/连环索引
  - d 遗物迁移：仅迁真准备效果；共鸣石/旧页徽章/封口绷带/双生符继续按 D6 事件挂点
  - e UI 与遥测：按窗口/来源显示，Prepared* 遥测
  - f 终局与存档：不写跨战斗存档，旧档按 D9
  - g 清理收口：删除旧字段/接口/测试，编译 0 error

## 2. 候选现状

| 项 | 候选 `fdb6f88` | D1 目标 |
|---|---|---|
| 存储 | `BattleSession.PreparedQueue._prepared`（唯一存储源） | 复用/封装，不新增并行注册表 |
| 窗口 | 4 个：`NextAttackPair`/`NextPlayerDirectHit`/`NextEnemyDirectHit`/`NextEnemyBlockConsume` | 新增 `NextPlayerPairResolved`；`NextAttackPair` 正式名 `NextPlayerAttackPair` |
| 来源身份 | `Source` 字符串（卡名） | `SourceKey = CardInstanceId + EffectSlotId`；来源卡离场/洗回不清理已登记准备 |
| 刷新 | 同来源+窗口+类型取较高值 | 保留；多字段效果的「较高合法值」需在 D1-a 明确 |
| 消费 | 4 窗口各自消费；配对缓存独立 | 三窗口事件接线；多段只扣一次；格挡全吸收仍消费 |
| 清理 | 战斗结束清空；显式 `ClearPrepared` | 终局清理；不写存档 |
| UI/遥测 | 无 | 按窗口/来源展示；PreparedRegistered/Refreshed/Triggered/Consumed/Expired |
| D2 基础 | `RuntimeStateClassification` + `LifecycleCleanupTests` 已实现 | 复用 D2 生命周期 |

## 3. 依赖状态

| 依赖 | 状态 | 说明 |
|---|---|---|
| D2 实例生命周期 | IMPLEMENTED（分支） | `fdb6f88` 已含；D1 可直接复用 |
| D4 有效命中 | GAP | D1 的 `NextPlayerDirectHit`/`NextEnemyDirectHit` 消费条件需 D4 的 `DamageResolved`/有效命中分类 |
| D5 整对消耗 | IMPLEMENTED | `ConsumePairResolved` 已有；D1 可复用 |
| D6 遗物时序 | PARTIAL | 四件遗物事件挂点与 `RevisitResolved` 等事件化待 D6 |
| D9 存档 | CONFLICT/GAP | 准备态不入档；D1-f 只按 D9 处理，不新增存档字段 |

## 4. 待实现细节（不阻塞启动，但需在 D1 内决定）

1. 多字段准备效果（值+次数+附加状态）的「较高合法效果值」比较规则。
2. `NextPlayerPairResolved` 与 `PairMatched` 的边界；技能配对是否属于该窗口。
3. 不同来源同窗口的 FIFO/优先级与准备消费时序。
4. UI 归属（信息区/卡面/HUD）与刷新时机。
5. 旧 `PreparedEntry.Source` 字符串迁移到 `SourceKey` 的兼容/清理路径。

## 5. 结论

- **D1：READY（待授权）**。合同、拆分、迁移基线、代码入口、测试口径均已具备；没有未决的所有者裁决。
- 实施前置：A1-1 验收通过 + 所有者 D1 实施授权。
- 本轮只做准备状态评估，不写 D1 生产代码。