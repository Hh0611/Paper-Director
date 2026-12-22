# Skill Map — 论文总师技能路由

> 只加载当前阶段需要的技能；运行态路径均相对 `$CODEX_HOME/skills/`；本地源目录仅用于维护。不要把全部技能一次性塞入上下文。

## 1. 总控与元技能

| 技能/角色 | 何时调用 | 作用 |
|---|---|---|
| `paper-director` | 所有完整论文、重大修订、审稿、rebuttal、交付任务 | 单一控制者：状态、路由、闸门、整合、最终审计 |
| `research-council` | 每个高影响闸门；投稿/定稿用 `full`，常规用 `standard` | 六透镜独立复核与 claim ceiling |
| `econ-writing-workflow` | 经济学英/中文写作、全稿规划、主要修改、语义 QA | 写作主入口与模块路由 |
| `econ-writing-workflow-multiagent` | 大型多智能体/分阶段写作项目 | 控制器、`paper_state`、角色交接、上下文预算 |
| `research-paper` | 从 idea 到 rebuttal 的 7-Agent 流水线；阶段入口判断 | 通用论文生产管线与状态文件 |

## 1b. AI科研技能包（10 项新增技能）

| 技能（已安装） | 何时调用 | 主要产物/边界 |
|---|---|---|
| `academic-research-suite` | 深度调研、系统综述/元分析、论文起草、模拟审稿、修改、实验计划；模糊主题先走 Socratic 收窄 | 按 `SKILL.md` 路由到对应 `ars/<workflow>/WORKFLOW.md`；不整包加载 |
| `brainstorming-research-ideas` | G1 需要产生/拓宽候选选题 | Diverge/Converge/Refine、候选排序；仅候选，不是证据 |
| `exploratory-data-analysis` | G2–G4 本地数据探索、缺失/泄漏/异常审计 | 授权/manifest/EDA 报告；未知格式 fail closed；Python 3.11+ |
| `ablation-planner` | G4/G6 主结果已通过 claim 校验后规划消融 | 组件/超参/设计消融计划；本地执行者评估可行性并运行 |
| `nature-ref-verifier` | G2/G6/G8 参考文献逐条多源核验 | Critical/Warning/Info 报告；离线标明未核验 |
| `check-reporting` | G6/G8 按指南审计报告完整性/偏倚风险 | 49 指南/工具、PRESENT/PARTIAL/MISSING；不是学术批评 |
| `bestpaper-writing` | G5 ML/CV/CS 顶会标题/摘要/引言/方法/实验/图规划 | 获奖论文风格；不用于经济学/中文期刊的默认规范 |
| `publication-chart-skill` | G5/G8 出版级图表、LaTeX 表与图表 QA | 选型/生成/导出/QA；依赖缺失透明失败 |
| `paper-review-zh-cn` | G6 中文稿件多领域叠加层审阅 | 只读审稿备忘录；未授权不改稿 |
| `ieee-transactions-review-response-engineer` | G7 IEEE Transactions 逐条返修回复 | 单条意见→证据链→实验/结果映射→Author Response Word；写前备份 |

## 2. G1 问题与贡献

| 技能/角色 | 何时调用 | 主要读/产物 |
|---|---|---|
| `researchagent` | 从种子论文/方向生成研究问题、方法、实验设计 | `references/pack/项目备注.md`、`code/pipelines/agents/*.py`；输出问题/假设/竞争解释 |
| `research-paper` → `idea-agent.md` | 从关键词或 rough idea 生成 3–5 个候选 idea | 候选 idea、novelty/贡献/难度、`idea_output.json` |
| `research-council` → Peirce, Avicenna, Sagan（+Arendt） | 锁定问题前 | 溯因卡、竞争假设、claim ceiling、利益相关者/价值边界 |
| `novelty-check` / `literature-review` | 需要快速查新时 | 新颖性检索结果；不得只凭记忆断言“首次” |

## 3. G2 文献、数据与证据

| 技能/角色 | 何时调用 | 说明 |
|---|---|---|
| `literature-review` | 综述、证据综合、引用核验 | 多源检索、DOI/撤稿核查、证据强度与不确定性 |
| `lit-review` | 结构模型/经济学近邻文献与差异定位 | 文献差异表、与模型设定对齐 |
| `pdf-explore` | 用户给 PDF/论文/报告时 | 解析全文、定位方法与结果页 |
| `arxiv-tools` | 检索/下载 arXiv 元数据、生成 BibTeX | 必须核验作者/年份/ID；WebSearch 结果不可直接落笔 |
| `research-paper` → `literature-agent.md` | 需要文献池、`references.bib`、Related Work 草稿 | 文献池、BibTeX、Related Work |
| `research-council` → Raman, Peirce | 合并多源证据、数据字典/测量方案前 | 证据等级、来源独立性、概念/构念清晰性 |

## 4. G3 理论建模与实证设计

### 理论/结构建模

| 技能 | 用途 |
|---|---|
| `strucmod` | 结构建模总入口：先读 `SKILL.md` 与 `rules/` 六条规则 |
| `setup-dsge` / `setup-cge-gtap` / `setup-ha-bewley` | 模型类型设定与 `spec.md` |
| `calibrate-from-moments` | 校准表、矩条件与来源 |
| `solve-perturbation` / `solve-vfi` | 求解策略 |
| `simulate-irf` / `counterfactual-run` | IRF 与反事实/政策实验 |
| `validate-steady-state` | 稳态与残差硬门槛（<1e-8） |
| `run-dynare` / `run-julia` / `run-matlab` / `run-pipeline` | 工具链执行 |
| `review-model` / `replicate` / `build-tables` | 模型复核、复现比较、结果表 |
| `render-paper` / `render-report` | 论文/报告渲染 |
| `agents/`：`model-reviewer`、`math-reviewer`、`numerics-reviewer`、`code-reviewer`、`pedagogy-reviewer`、`paper-reviewer`、`verifier` | 各门禁的审稿子智能体 |
| `research-council` → Avicenna, Peirce, Pasteur, Raman | 机制闭合、因果层级、边界、复现与测量 |

### 实证/因果分析

| 技能/角色 | 用途 |
|---|---|
| `causal-copilot` | 数据检查、因果发现/推断、图修正、稳健性、报告 |
| `example-stats` | 纯 Python 描述统计、分位数、z-score、相关 |
| `figure-composer` / `figure-style` | 论文组图、视觉规范与可读性 |
| `research-council` → Pasteur, Raman, Peirce, Sagan（政策加 Arendt） | estimand、泄漏/混杂、异常、替代解释、政策边界 |
| `research-council/templates/experiment-contract.yaml` | 实验前契约、停止规则、负结果登记 |
| `research-council/templates/measurement-audit.md` | 构念—指标—误差—异常审计 |

### 机器学习与因果推断

- 工作流：`ml-causal-workflow.md`；模板：`templates/ml-causal-decision-brief.md`。
- 工具：`causal-copilot`（发现/推断/稳健性）、`example-stats`（描述统计）、`research-council` Pasteur/Raman/Peirce。
- 适用：预测/分类、变量构建、ATE/CATE、DML、因果森林、异质性效应；必须先区分预测与因果任务。

### 非结构化数据测量

- 工作流：`unstructured-data-workflow.md`；模板：`templates/unstructured-measurement-plan.md`。
- 适用：PDF/OCR/文本、图像、音频变量构建；LLM 标注、Embedding、传统特征、人工金标准、稳定性与面板匹配。
- 审查：`research-council` Raman（测量效度）、Pasteur（复现/泄漏）、Arendt/Sagan（隐私、伦理、高风险个体推断）。

### 复杂网络与多主体仿真

- 工作流：`network-abm-workflow.md`。
- 适用：节点/边/权重、中心性、社区发现、动态网络、ERGM、ABM/GABM/SABM；强调构造规则、校准、验证与可复现。
- 审查：Avicenna（机制/边界）、Peirce（识别/替代解释）、Pasteur（仿真校准与复现）、Raman（网络构造敏感性）。

### 顶刊论文复刻

- 工作流：`replication-workflow.md`；模板：`templates/replication-checklist.md`；配合 `replicate` 技能。
- 适用：replication 模式：论文拆解、数据/变量/模型复刻、多智能体分工、结果对照、差异诊断与复刻报告。
- 审查：full council；特别关注 Pasteur（复现/偏差）、Raman（测量）、Peirce（论证）、Sagan（边界/过度声称）。

## 5. G5 写作、图表与叙事

| 任务 | 首选技能 | 补充 |
|---|---|---|
| 英文经济学论文/章节/重构 | `econ-write` + `econ-writing-workflow` | `research-paper` writing/figures/review agents |
| 中文顶刊（经济研究、管理世界等） | `cn-top-econ-writing` + `econ-write` | `econ-writing-workflow` 的结构/论证模块 |
| 通用 CS/跨学科论文 | `research-paper` | `paper-narrative`、`proofread` |
| 图表/表格设计 | `econ-table-figure-design` | `figure-composer`、`figure-style`、`visualize` |
| 结构模型各节写作 | `write-introduction`、`write-model-section`、`write-calibration-section`、`write-solution-section`、`write-results-section`、`write-conclusion` | `academic-writing-style.md` |
| 叙事与故事线 | `paper-narrative` | `research-council` Sagan/Peirce |
| 表达润色/校对 | `proofread`、`econ-write` | 引用/数字一致性复核 |
| 参考文献管理 | `manage-bibliography`、`research-paper/scripts/verify_citations.py` | 核验 DOI/作者/年份 |

## 6. G6 独立审稿与 G7 修改/rebuttal

| 技能/角色 | 用途 |
|---|---|
| `researcher-review` | 模拟 CycleReviewer/DeepReviewer 多视角评审；无权重时明确标为提示词级模拟 |
| `research-council`（full/standard） | 六透镜投稿前审查与 `council-verdict.md` |
| `devils-advocate` | 反方拷问与 `reject reasons` |
| `research-paper` → `review-agent.md` / `rebuttal-agent.md` | 模拟审稿、rebuttal 结构与逐条回应 |
| `aris` / `sibyl` | Agon 的 idea/proposal/experiment 审查、辩论与修正回路 |
| `research-council/references/conflict-resolution.md` | 解决负结果、claim ceiling 与角色规则冲突 |
| `research-council/templates/council-verdict.md` | 记录 lens findings、blockers、dissent、human decisions |

## 7. G8 交付与渲染

| 技能 | 何时调用 |
|---|---|
| `latex:latex-compile` | 编译 `.tex`、排查 TeX 错误与 PDF 输出 |
| `pdf:pdf` | 生成/读取/渲染/验证 PDF 版式 |
| `documents:documents` | `.docx` / Word 文档创建、修订、批注与渲染 QA |
| `spreadsheets:Spreadsheets` | `.xlsx`/`.csv` 数据附录、表格、图表与公式 |
| `presentations:Presentations` | 答辩/报告 PPT/幻灯片 |
| `visualize:visualize` | 图表可视化、图形核查 |
| `render-paper` / `render-report` | 结构建模模板的论文/报告渲染 |

## 8. 不相关技能的边界

`alphafold2`、`boltz`、`chai1`、`diffdock`、`proteinmpnn`、`scgpt`、`scvi-tools` 等生物/蛋白/单细胞技能仅在用户明确涉及对应领域时调用；普通经管/社会科学论文不要为了“用上所有技能”而强行调用。