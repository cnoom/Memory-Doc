# P09–P12 历史 Player 证据复用核对

基线：MemoryRouge `a208b79`（游戏数据与 `88a635b` 无差异）；诊断/生产 Player EXE SHA256 `f083b0e8…`（与 Balance-02 F5 相同）；Unity `6000.3.27f1`。

## P09 奖励及商店投放

- Balance-02 F5 生产 Player 走查：菜单→新游戏→地图→2 场战斗→奖励→商店→事件→精英战；截图与 `player-smoke.log` 见 `G:\project\memoryrouge-balance-01-evidence\b02\candidate-player\`。
- 奖励/商店卡池由正式 `RewardOfferings` 39/39/18 与 `ShopShelf` 生成；本次未改池/权重/价格。
- 结论：可复用（玩家侧投放行为）；本轮 human_player 会再次覆盖奖励/商店选择。

## P10 战斗胜利

- Balance-02 F5 生产 Player 战斗胜利（第一战 23 翻牌 4 配对 HP 60→60；第二战 13 翻牌 2 配对 HP 60→53），截图 `candidate-battle.png`/`candidate-battle2.png`。
- 本轮 human_player 会重新执行真实战斗并记录 victory/章节推进。
- 结论：可复用 + 本轮补充。

## P11 战斗失败

- Balance-01 真实 Player 精英战 `memory-thief` 105 翻牌仅 1 配对、12 次敌攻、HP 53→0 死亡（诊断但不作为数值裁决）。
- 证明正式 Player 的失败结算/死亡流程可执行；本轮 human_player 若出现战败也会记录。
- 结论：可复用（失败流程证据）；不作为平衡性结论。

## P12 同版本存档恢复

- Balance-02 F5：继续游戏旧档可载入并进入战斗；同版本存档读取 PASS。
- Balance-01/GUIACC `stepC_resume.py`：二章存档后 taskkill→重新 launch→继续游戏→对比章/金/血/遗物/牌库；脚本保留在 `tools/guiacc/`。
- 本次未改存档 schema；本轮 human_player 的 save/resume 检查可补充。
- 结论：可复用（同版本存档）；本轮按需补跑。

## 限制

- 以上历史证据的生产游戏数据与当前 main 等价，EXE 哈希相同；但历史 Player 构建未包含 42% 恢复后的专项断言，P07/P08 必须由本轮 Player 实证。
- P09–P12 不能替代 P01–P08 的商店/成长专项；仅用于避免重复证明相同功能。