# V7.3-Balance-Final 证据

日期：2026-11-30
状态：FROZEN

## 内容

| 文件 | 说明 |
|---|---|
| `b06_final_audit.json` | 89 个自然第三章 Boss 样本的胜负对比、HP 分层、构建成熟度、受控检查点汇总 |
| `manifest.json` | 身份、数据规模、文件 SHA256 与实验脚本哈希 |
| `SHA256SUMS` | 本目录证据校验 |

## 关键结果

- 自然样本：89 次第三章 Boss 尝试，14 胜，15.7%；技术失败 0。
- 入场 HP 中位：胜 44.5 / 负 27.0；≤20 HP 的 28 次尝试 0 胜。
- 第三章 Boss 前承伤中位：胜 28.5 / 负 42.0；首个战斗→Boss 掉血中位：胜 0.5 / 负 17.0。
- 构建成熟度（二章结束口径）：不成熟 14.3%、成型 1 19.6%、成熟 9.1%；无单调关系。
- 受控检查点：89 × 4 HP 场景 × 3 Boss MaxHp × 20 种子 = 21,360 场，0 错误。
- Boss MaxHp 320→288→256 在 actual 场景仅 1.24%→2.19%→2.36%；≤20 HP 为 0/560、0/560、1/560。

## 原始数据

- 自然样本：`G:\project\memoryrouge-balance-01-evidence\b05\formal`
- 受控数据：`G:\project\memoryrouge-balance-01-evidence\b06\controlled`
- 审计输出：`G:\project\memoryrouge-balance-01-evidence\b06\analysis\b06_final_audit.json`

## 复现

```bash
py -3.11 tools/balance/b06_final_audit.py \
  --formal G:/project/memoryrouge-balance-01-evidence/b05/formal \
  --control G:/project/memoryrouge-balance-01-evidence/b06/controlled \
  --out G:/project/memoryrouge-balance-01-evidence/b06/analysis/b06_final_audit.json
```

受控 Runner 为实验分支 `exp/v73-balance-05` 的 `D7BuildPairRunner`；运行环境 Unity `6000.3.27f1`。受控数据不携带遗物、升级标记与完整桌面/记忆状态，绝对胜率不可与自然 Run 直接比较。

## 限制

- 自然样本仅 89 次 Boss 尝试、14 胜，亚组 CI 较宽。
- 受控检查点为自然牌组 + 入场 HP 的近似，不是完整战斗快照。
- Boss MaxHp 诊断仅改 MaxHp，阶段阈值/攻击/狂暴/污染均未改。
- 真人体验未在本阶段完成；列入 RC OWNER_TEST_REQUIRED。