# Paper Director 论文总师

**以证据为核心的高质量论文生产元智能体。**

<sub>单一总控 · 六透镜独立议会 · 九道质量闸门 · 真实交付验证</sub>

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Codex Skills](https://img.shields.io/badge/Codex-Skills-blue.svg)
![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-purple.svg)
![Status](https://img.shields.io/badge/status-v1.0.0-0E7C86.svg)

[English](README.md) | [中文](README.zh-CN.md)

![Paper Director 封面](assets/cover_hero.png)

## Paper Director 是什么

Paper Director（论文总师）是一套面向学术论文生产的 **元智能体 / 编排型 Skill**。它不是一个“一次生成全文”的写作助手，而是把研究项目组织成一条有状态、可审计的论文生产线：

- 判断每个阶段应该调用哪个专业 Skill 或子智能体；
- 维护项目状态与主张—证据账本；
- 执行证据、复现与科研诚信闸门；
- 通过 **Research Council 研究议会** 进行多视角独立审查；
- 产出能够真实编译、渲染、核验的论文、审稿报告、回复信与交付物。

本项目遵循 [AGENTS.md](https://agents.md) 规范，适用于 Codex 及兼容 Agent Skills 的工作流。

## 为什么它不同于普通写作助手

| 常见做法 | Paper Director |
|---|---|
| 同一模型写稿并自评 | 六大独立透镜：测量、溯因与逻辑、体系与机制、怀疑与公共理性、制度与伦理、实验卫生与复现 |
| 结论和证据散落在聊天中 | 证据优先的主张账本：每条主张都有证据、反证、适用范围、状态与措辞上限 |
| 线性提示词，出错后补救 | G0–G8 状态机，明确每个阶段的输入、产物、退出门与状态 |
| 机械套用模板 | 对 127 篇 DeepSeek 语料与 144 篇主题精选进行双库联合蒸馏，并过滤高风险建议 |
| 生成草稿就算完成 | 必须真实编译、渲染、核对引文、检查报告规范并完成最终审计 |
| 工具很多但缺少编排 | 单一总控统一调度专业 Skill、子智能体与质量闸门 |

## 系统架构

![Paper Director 四层协同架构](assets/fig1_architecture.png)

四层协同架构：

1. **编排层**：Paper Director 总控，负责状态、路由、闸门与冲突裁决。
2. **能力层**：覆盖选题、文献、建模、实证、写作、图表、审稿、修改与交付的专业技能。
3. **治理层**：Research Council 六透镜独立审查。
4. **证据层**：项目状态、主张证据账本、测量审计、实验契约、运行记录、议会判词与最终审计。

## G0–G8 全流程闸门

![G0-G8 全流程](assets/fig2_pipeline.png)

| 闸门 | 阶段 | 退出条件 |
|---|---|---|
| G0 | 接单与范围 | 目标、期刊、语言、交付物与约束明确 |
| G1 | 问题与贡献 | 研究问题可回答、可证伪，竞争解释已考虑 |
| G2 | 文献与证据 | 关键引用可核验，证据缺口有解决计划 |
| G3 | 理论与实证设计 | 设计能回答研究问题，假设、估计目标与边界明确 |
| G4 | 执行与分析 | 真实产物存在，结果可复现，负结果已记录 |
| G5 | 写作与图表 | 主张与证据对齐，图表与数据一致，无实现痕迹 |
| G6 | 独立审稿 | 无未决阻断项，主要问题已修复或收窄结论 |
| G7 | 修改与回复 | 每条意见都有行动或证据支持 |
| G8 | 最终交付 | 文件可编译/渲染，引文、数字、报告规范与格式全部通过 |

## Research Council 独立研究议会

![Research Council 六透镜](assets/fig3_council.png)

| 透镜 | 核心问题 | 典型产物 |
|---|---|---|
| Raman | 测量有效吗？信号能与噪声区分吗？ | 测量审计、证据等级、措辞上限 |
| Peirce | 概念清晰吗？有哪些竞争解释与反驳条件？ | 溯因卡、假设账本、论证图 |
| Avicenna | 机制闭合吗？因果层级与边界清楚吗？ | 因果层级表、机制边表、边界登记 |
| Sagan | 是否过度声称？反证与广泛影响是否处理？ | 主张边界、反证清单、公众摘要 |
| Arendt | 谁受益、谁缺席、谁负责？ | 公共判断备忘录、利益相关者图、人类决策项 |
| Pasteur | 对照、泄漏、负结果与复现是否过关？ | 实验契约、泄漏审计、负结果记录 |

六透镜首轮独立工作，不做多数投票；任何证据或伦理阻断项都可以停止下游推进，规范与价值冲突交由人工判断。

## 证据与主张治理

![证据可信闭环](assets/fig4_evidence_loop.png)

Paper Director 把每个核心主张当作可追踪对象，而不是一段文字：

- **主张证据账本**：主张类型、证据等级、反证、适用范围、状态与措辞上限；
- **测量与异常审计**：构念效度、异常值、缺失与证据强度；
- **实验契约与运行记录**：假设、估计目标、停止规则、负结果与运行证据；
- **最终审计**：引文、数字、图表、报告规范与交付就绪度。

硬性规则：不得编造数据、引用、结果或审稿分数；每个数字必须可追溯；证据不足必须标为待补或暂定；估算值不得冒充实验证据。

## 仓库包含什么

| 路径 | 内容 |
|---|---|
| skills/paper-director/ | 总控 Skill：G0–G8 闸门、路由、模板、提示工程、方法工作流与质量清单 |
| skills/research-council/ | 六透镜独立审查层：角色卡、路由矩阵、冲突协议与模板 |
| docs/ | 架构、快速开始、依赖、使用指南与中文介绍册（DOCX/PDF） |
| examples/ | 可直接复制的 AGENTS.md 路由与提示词示例 |
| scripts/ | 一键安装与仓库校验脚本 |
| assets/ | 文档中使用的原创图示 |

本仓库核心只包含 **Paper Director 总控** 与 **Research Council 审查层**。作者参考部署中还集成了 83 项技能与 10 大科研专项（深度调研、探索性数据分析、消融设计、引文核验、报告合规、顶会写作、出版图表、中文审稿、IEEE 返修等）。第三方技能不在本仓库直接再分发，详见 [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)。

## 快速开始

### 安装核心技能

Windows PowerShell：

~~~powershell
.\scripts\install.ps1
~~~

macOS / Linux：

~~~bash
bash scripts/install.sh
~~~

安装脚本会把 skills/paper-director 与 skills/research-council 复制到 Codex 技能目录：

- Windows：%USERPROFILE%\.codex\skills\
- macOS / Linux：$HOME/.codex/skills/

也可以手动复制到项目级 .codex/skills/。安装后请新开一个 Codex 会话。

### 立即试用

~~~text
用 paper-director 帮我规划一篇关于[研究主题]的完整论文，目标期刊是[期刊/会议]。
现有材料：[数据、文献、初稿、前期结果]。
请从 G1 开始，先给出研究问题、竞争解释与主张证据账本，再进入大纲和写作。
~~~

更多示例：[examples/prompts.md](examples/prompts.md)。

## 工作模式

| 模式 | 使用场景 |
|---|---|
| full | 从想法到投稿包的完整论文生产 |
| resume | 读取 research_state.json，从断点继续 |
| section | 只写或修改一个章节、摘要或图表 |
| audit | 审查已有初稿、数据包、模型或证据 |
| revision | 修改稿件并准备回复信 |
| replication | 顶刊论文拆解、复刻、结果对照与差异诊断 |
| measurement | 构建并验证文本、图像、音频或网络变量 |
| delivery | 编译、渲染、导出并做最终一致性检查 |

## 用户将获得

- 完整论文/报告、图表、表格、附录与参考文献；
- 可信证据包：主张证据账本、测量审计、运行记录与最终审计；
- 独立审稿报告、修改优先级、回复信与答辩支持；
- 兼容 Markdown、LaTeX、PDF、DOCX、XLSX、PPTX 等交付格式。

## 可信保障

- **不编造**：不编造论文、作者、数据、结果、审稿分数或模型运行记录。
- **可追溯**：每个定量结论都能回到数据、结果产物或已核验外部来源。
- **独立审查**：关键判断经过六透镜独立审查，并保留少数异议。
- **诚实标注缺口**：缺少数据、权重或依赖时标记 blocked / pending，不伪造结果。
- **真实交付**：LaTeX 编译、PDF/DOCX 渲染、引文核对、报告规范与最终审计均属于工作流。

## 文档

- [架构说明](docs/ARCHITECTURE.md)
- [快速开始](docs/QUICKSTART.md)
- [使用指南](docs/USAGE.md)
- [依赖与第三方技能](docs/DEPENDENCIES.md)
- [中文介绍册 DOCX](docs/Paper_Director_Introduction_zh-CN.docx)
- [中文介绍册 PDF](docs/Paper_Director_Introduction_zh-CN.pdf)
- [示例 AGENTS.md](examples/AGENTS.md)
- [示例提示词](examples/prompts.md)
- [贡献指南](CONTRIBUTING.md)
- [安全说明](SECURITY.md)

## 贡献

欢迎提交新领域工作流、专业适配器、证据模板与示例。提交 Pull Request 前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

Paper Director 与 Research Council 以 MIT License 发布。依赖指南中提到的第三方技能遵循各自许可证，详见 [NOTICE.md](NOTICE.md)。
