# Paper Director（论文总师）

`paper-director` 是本对话所有科研技能的**统一元智能体入口**。它不重复实现底层能力，而是负责：

1. 判断用户要写的论文类型、语言、期刊/会议和交付物；
2. 维护 `research_state.json` 与 `claims/claim-ledger.yaml`；
3. 按 G0–G8 闸门调用研究、写作、建模、实证、图表、审稿、rebuttal 与排版技能；
4. 在关键节点召集 `research-council` 六透镜（Raman/Peirce/Avicenna/Sagan/Arendt/Pasteur）；
5. 强制执行证据追溯、claim ceiling、负结果登记、复现与最终渲染校验；
6. 让论文项目可断点续跑、可审计、可复核。

## 安装位置

- 源目录：`D:\论文写作\科研Agent技能包\_增强层\paper-director\`
- 用户级技能：`C:\Users\Hong\.codex\skills\paper-director\`

## 使用示例

- `用 paper-director 从零开始写一篇关于……的论文，目标期刊……`
- `用 paper-director 续跑当前项目，先做文献和识别策略`
- `用 paper-director 对这篇初稿做投稿前审稿和修改`
- `用 paper-director 根据审稿意见准备 rebuttal 和修改稿`

## 与现有技能的关系

`paper-director` 是编排者，不替代：`research-council`、`researchagent`、`causal-copilot`、`researcher-review`、`research-paper`、`strucmod` 及各原子技能、`econ-*` 写作技能、`aris`/`sibyl`、`latex`/`pdf`/`documents`/`spreadsheets`/`presentations`。具体路由见 `references/skill-map.md`。
## DeepSeek 127篇提示词汇编蒸馏增强（2026-12-21）

已对 `《Deepseek提示词》合集汇编（127篇）.docx` 进行完整提取与拆解（127篇、759,261字符），将可用模式固化为：

- `references/prompt-engineering.md`：八段式提示词骨架、8种模式与拒绝清单
- `references/section-blueprints.md`：摘要/引言/文献/理论/方法/结果/讨论/结论/投稿/rebuttal/proposal 的分节蓝图
- `references/paper-reading-protocol.md`：八维顶刊深读协议
- `references/deepseek-127-distillation.md`：统计、高频构件、语料缺口、风险内容与采纳清单
- `templates/prompt-card.md`、`templates/paper-reading-note.md`

同时明确过滤掉汇编中的不当建议：模拟实验数据写 Results、降 AI/查重检测率、无依据加强措辞、营销式工期承诺等。原始提取与统计保存在 `D:\论文写作\output\source_notes\`。

## 主题分类版 AI 论文提示词蒸馏增强（2026-12-21）

已对 `D:\论文写作\《AI论文写作提示词精选（主题分类版）》.docx` 完成全文提取与拆解：144 篇、826,409 字符、6 大主题；其中 103 篇标题与 DeepSeek 127 篇语料重合，41 篇为新增大纲、文献综述、双语提示与修改内容。新增：

- `references/ai-prompts-themed-distillation.md`：结构统计、主题分布、与前版重叠、可迁移价值与风险清单
- `references/literature-review-workflow.md`：综述规划、检索、筛选、数据提取、质量评价、综合与写作
- `references/outline-and-roadmap.md`：三种大纲变体、章节对齐矩阵、技术路线图与自我纠错
- `references/revision-and-originality.md`：分层修改、意义保持审计、合法转述与自然学术风格
- `templates/lit-review-search-log.md`、`templates/outline-alignment-matrix.md`、`templates/revision-log.md`

同时明确拒绝第 5 主题中的规避检测导向：不得以“降 AI 率/降查重率/规避 AI 检测/翻译往返伪装”为目标；改写必须保留原意、数据、引用与限定条件。原始提取与统计保存在 `D:\论文写作\output\source_notes\ai_prompts_theme\`。

## AI 编程基座与科研智能体课程蒸馏增强（2026-12-21）

已对“AI编程基座与科研智能体（Agent）Skill开发”课程材料完成拆解（5 大专题、15 个实操案例）：吸收本地/Web 协同、Skill 治理、单/多 Agent 协作、ML/因果、非结构化变量构建、网络与 ABM、顶刊复刻等方法；不采纳“300+ Skill/付费大礼包”等未经核验的营销声明。新增或更新：

- `references/agent-operating-model.md`：本地/Web 分工、工具选择、Skill 治理、单/多 Agent 协作
- `references/ml-causal-workflow.md`：预测 vs 测量 vs 因果、模型训练评估、DML、因果森林
- `references/unstructured-data-workflow.md`：文本/图像/音频测量、LLM 标注、人工金标准与质量验证
- `references/network-abm-workflow.md`：网络构建、中心性、社区发现、动态网络与 ABM/GABM/SABM
- `references/replication-workflow.md`：顶刊论文拆解、数据/变量/模型复刻、结果对照与差异诊断
- `references/ai-agent-course-distillation.md`：课程拆解、能力映射与风险过滤报告
- `templates/ml-causal-decision-brief.md`、`templates/unstructured-measurement-plan.md`、`templates/replication-checklist.md`

同时更新了 `SKILL.md`、`references/skill-map.md`、`references/phase-gates.md`、`references/quality-checklist.md`、`templates/research_state.json`。

## AI科研技能包（10 项技能）安装与融合（2026-12-21）

已把 `D:\论文写作\AI科研技能包` 内的 10 个标准 Skill（457 个文件）完整安装到 `C:\Users\Hong\.codex\skills\`，并通过哈希/命名/Codex 发现校验：

- `academic-research-suite`、`brainstorming-research-ideas`（选题与调研）
- `exploratory-data-analysis`、`ablation-planner`（数据与实验设计）
- `nature-ref-verifier`、`check-reporting`（文献与报告合规）
- `bestpaper-writing`、`publication-chart-skill`（写作与图表）
- `paper-review-zh-cn`、`ieee-transactions-review-response-engineer`（审稿与返修）

新增 `references/ai-research-pack-distillation.md`，并把十项技能接入 `SKILL.md`、`references/skill-map.md`、`references/phase-gates.md`、`references/quality-checklist.md`、`references/subagent-protocol.md` 与 `templates/research_state.json`。其中重点吸收了 ARS 的 Socratic 收窄、10 阶段学术流水线、五审稿人配置、完整性/7 类 AI 研究失败模式，以及 EDA、消融、引文核验、报告规范、出版图表、中文审稿和 IEEE 逐条返修流程。