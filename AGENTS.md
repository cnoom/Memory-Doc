# 《记忆勇者》策划文档仓库

本仓应只保存玩法、系统和内容策划文档，主要位于 `docs/design/`。Unity 工程位于 [MemoryRouge](https://github.com/cnoom/MemoryRouge)。

## V7.4 玩家体验快速迭代（2026-12-04 所有者裁决）

- 当前阶段：V7.4，真实玩家反馈驱动，目标为 Windows PC Demo 体验完善。
- 当前已实现的游戏规则、数值、交互和运行行为，以 MemoryRouge 实际实现为事实基准；策划仓反向对账，记录现行规则、已确认的新设计和待处理差异。
- 不把现有实现中的疑似缺陷自动认定为合理设计；有冲突时保留证据并提交所有者裁决。未确认的候选方案不等于实施授权。
- 玩家反馈进入问题池；确认实施后进入开发待办或对应实现仓 Issue，复测后关闭。按风险执行必要回归，不为文档同步改动生产代码或降低门禁。
- 历史设计、冻结合同及验收证据保留原貌；与当前实现冲突的历史条款不再作为现行依据。公开策划仓仅记录适宜公开的玩法事实，不复制私有源码、日志或内部证据。

## 当前目标平台与验收边界（2026-12-03 所有者裁决）

- 《记忆勇者》当前仅面向 Windows PC；暂不考虑 Android/iOS 等移动端移植。
- Demo 与正式版本以 Windows 为目标，任务书、问题分级及验收矩阵不得将纯移动端适配、触摸真机或移动端构建列为待办、缺陷或交付门槛；此类事项标记 OUT_OF_SCOPE / Not Planned。共通问题仍按 Windows 场景验收。
- 不为移动端安排专项适配或清理现有触摸实现；未来仅在所有者明确启动移植后重新评估。历史 NOT_VERIFIED 记录保留其原始证据含义，不代表现行验收债务。
- 平台范围正本见 [项目总览](docs/design/00-项目总览.md)，相关任务见 [MemoryRouge #92](https://github.com/cnoom/MemoryRouge/issues/92)。

## 美术资源迁移与源仓清理（2026-11-18）

- **美术规范与制作说明正本**：[Memory-Art](https://github.com/cnoom/Memory-Art) 的 `docs/design/`。
- **美术工具正本**：Memory-Art 的 `tools/art/`。
- **正式图片、候选审稿、独立交付资源包**：已于 2026-11-18 完成迁移至 Memory-Art（`versions/v1/` 正式包 + `archive/unversioned/` 归档）；逐文件对账见 [migration-manifest.json](https://github.com/cnoom/Memory-Art/blob/main/docs/migration-manifest.json)。Memory-Art 是唯一美术资源正本。
- 后续 AI 生图、资产 ID、规格、命名和发布审核请先参考 Memory-Art 的 `docs/design/13-开发AI美术资源使用说明.md`（注意其页首「历史路径说明」）。**`developer-asset-registry.json` 是 2026-11-09 历史快照，不是当前正式资源清单正本**；当前正式美术资源清单以 Memory-Art `versions/v1/资源索引.json` 为准。journal_*_a01 已按 2026-11-01 用户裁定退役，不得重新作为生产资源投放。发布需要用户确认；不能把候选审稿图当作正式资产。
- **Phase 4 源仓清理**：本次独立清理变更删除 Memory-Doc 中已迁移的资源目录与美术专项文档副本，精确范围见 [Phase 4 清理记录](docs/art-source-cleanup-2026-11-18.md)。该变更合并后，Memory-Doc 不再保留这些副本；Git 历史保持不变。

**V7.4 已实现事实以 MemoryRouge 为基准；待实施的新策划以所有者确认后的本仓玩法文档为准；美术视觉决策以 Memory-Art 为准。** 不要仅凭历史记录覆盖用户最新裁决。


## 双仓库整理执行合同

策划仓与美术仓的最终边界、文件分类、混合文档拆分和清理顺序，统一遵循 [Memory-Art 仓库清理执行规范](https://github.com/cnoom/Memory-Art/blob/main/docs/repository-boundaries-and-cleanup.md)。本仓只保留玩法/系统/内容策划文档及其文本型附件。美术资源、候选审阅、艺术制作脚本和美术专项文档统一在 Memory-Art 维护；不得在本仓恢复或继续维护已迁移副本。

## 个人策划记录（轻量工作台）

- [问题池](docs/backlog/问题池.md)：已观察到的问题；[灵感池](docs/backlog/灵感池.md)：新想法及优化建议；[开发待办](docs/backlog/开发待办.md)：用户已确认需要实施的事项。
- 用户可直接用自然语言描述，AI 负责分类、去重、编号、记录和更新；不要求用户填写模板。记录时保留原意，不把推测写成事实，未确认的优先级和版本保持待定。
- 记录不等于采纳，采纳不等于授权实施。未经用户确认，不得把问题或灵感转为开发待办，不得据此改动正式策划、冻结合同或生产代码。
- 转待办时用 P/I/T 编号关联，不复制长篇内容；程序缺陷和美术执行任务如已有对应仓库正本，使用链接引用。已关闭记录保留，避免重复讨论。
- 只在准备实施时细化正式策划和验收标准。日常记录不要求单独报告、会议、额外审批或重复维护。
