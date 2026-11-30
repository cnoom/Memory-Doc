# V7.3-RC 证据

日期：2026-11-30
状态：RC_READY_WITH_LIMITATIONS（OWNER_TEST_REQUIRED）

## 内容

| 文件 | 说明 |
|---|---|
| `identity.json` | 三仓/Unity/合同/文件哈希 |
| `test_summary.json` | EditMode 73/73、PlayMode 1660/1661 + Explicit skip |
| `data_identity.json` | 96 卡/33 遗物/39/39/18/Boss/ArtKeys |
| `data_art_summary.md` | 美术逐文件对比摘要 |
| `build_notes.md` | 正式/诊断构建、设置漂移、禁用字符串 |
| `formal_build_identity.json` | 正式试玩包完整文件哈希 |
| `diagnostic_build_identity.json` | 诊断 Player 身份（含 GUIACC/RcPerfProbe） |
| `perf_summary.json` | 诊断 Player 帧时间 |
| `package_manifest.json` | 试玩包目录/ZIP 身份 |
| `runs/` | Player Run 结构化结果 |
| `screenshots/` | 主菜单、地图、奖励、营地、遗忘君王 |
| `SHA256SUMS` | 本目录校验 |

## 关键结论

- 全量回归通过，0 failed；正式 Player 构建/冒烟/continue 通过。
- 两次真实遗忘君王战分别把 Boss 打到剩余 59/320、62/320，均战败；未取得 Player 胜利。
- 三章胜利由 PlayMode 受控流程覆盖；正式 Player 胜利路径列入 RC 债务。
- Windows 试玩包与 ZIP 已生成；ZIP 解压独立启动 PASS。
