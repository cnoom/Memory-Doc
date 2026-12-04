# 仓库边界（Memory-Doc 侧）

本仓只保留玩法、系统与内容策划文档及文本型策划附件（JSON/YAML/CSV/Mermaid 等）。美术二进制、审阅候选、UI 视觉稿、艺术制作脚本与正式美术资源副本不在本仓长期保留。

- 最终职责边界、文件分类表、混合文档拆分与清理顺序的**唯一操作合同**：[Memory-Art docs/repository-boundaries-and-cleanup.md](https://github.com/cnoom/Memory-Art/blob/main/docs/repository-boundaries-and-cleanup.md)。
- 美术视觉正本：Memory-Art（版本规则见其 `docs/art-versioning.md`）。Unity 运行时事实：MemoryRouge。
- 跨仓引用一律使用 GitHub 链接指向对应仓库正本，不在本仓复制第二份继续维护。

## V7.4 玩家体验快速迭代（2026-12-04 所有者裁决）

- 当前阶段：V7.4，真实玩家反馈驱动，目标为 Windows PC Demo 体验完善。
- **Memory-Doc 始终是玩法、系统、内容及交互设计的正式正本；后续必须先更新并确认策划案，再实施 MemoryRouge。** 仅 V7.4 启动时的一次性基线同步，以 MemoryRouge 当前实际实现为对账依据，核验后将已认可的实现差异写回策划案；同步验收后立即结束该例外，不构成长期反向同步授权。
- 不把现有实现中的疑似缺陷自动认定为合理设计；有冲突时保留证据并提交所有者裁决。未确认的候选方案不等于实施授权。
- 玩家反馈进入问题池；确认实施后进入开发待办或对应实现仓 Issue，复测后关闭。V7.4 常规迭代采用轻量验收：实现后仅要求确认变更符合已确认策划，且 Windows 游戏运行安全、稳定；按改动范围检查编译、启动、相关流程、崩溃/卡死、存档数据损坏等实际风险，必要时进行针对性人工试玩。不强制新增或运行自动化测试、全量回归、固定门禁、实验矩阵或大型验收报告。现有测试、工具、CI 配置与历史证据保留，自动化仅按实际需要辅助排查，不作为 V7.4 常规任务的新增验收要求；现有仓库技术性合并限制如有阻塞须如实说明，不擅自绕过。 不为文档同步改动生产代码。
- 历史设计、冻结合同及验收证据保留原貌；与当前实现冲突的历史条款须逐项核验并明确裁决，不得仅因实现不同而自动废止。公开策划仓仅记录适宜公开的玩法事实，不复制私有源码、日志或内部证据。

## 迁移与清理状态（2026-11-18）

- **Phase 1–3 已完成**：Memory-Art#2 与 Memory-Doc#6 已按顺序合并；双仓落地树与本地验收树一致，27/27 条跨仓 GitHub URL 有效，migration-manifest 2250 条记录完成复核；Memory-Art `versions/index.json.latestReady=true`。
- **Phase 4 源仓清理**：本次独立清理变更删除 Memory-Doc 中已迁移的美术副本：`Assets/` 505 文件、`ImageReview/` 1190 文件、`美术资源v1/` 468 文件、`tools/art/` 87 文件，以及 10 个已迁移的美术专项文档/台账文件。精确清单与源树基线见 [Phase 4 清理记录](./art-source-cleanup-2026-11-18.md)。
- 美术资源与视觉规范唯一正本为 [Memory-Art](https://github.com/cnoom/Memory-Art)；正式 v1 清单为 [资源索引.json](https://github.com/cnoom/Memory-Art/blob/main/versions/v1/资源索引.json)。玩法、交互与系统策划继续以本仓为准；Unity 运行时事实以 [MemoryRouge](https://github.com/cnoom/MemoryRouge) 为准。
- 本次只从 Memory-Doc 当前工作树删除副本，**不重写或清理 Git 历史**；MemoryRouge 未修改。