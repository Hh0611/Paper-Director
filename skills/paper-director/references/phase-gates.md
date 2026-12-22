# Phase Gates — G0–G8 阶段门禁

每个闸门必须：读取输入 → 执行/调用技能 → 落盘产物 → 更新 `research_state.json` → 通过议会/专业审查 → 记录 `PASS / CONDITIONAL / BLOCKED`。上一闸门未通过，不得把下游标记为 `validated`。

## G0 接单与范围（Intake）
- **读取**：`AGENTS.md`、已有 `research_state.json`、用户材料、目标期刊/会议要求。
- **执行**：判断模式（full/resume/section/audit/revision/delivery）；确认学科、语言、交付物、数据与资源约束；建立目录与状态文件。
- **产物**：`research_state.json`、`output/00_project_brief.md`。
- **退出条件**：目标与范围明确；缺少但会影响方向的信息已向用户确认或标为 `unknown`。


- **套件入口**：需要深度调研/论文起草/模拟审稿/实验计划时可路由 `academic-research-suite`，先读根 `SKILL.md` 再按意图读对应 `ars/*/WORKFLOW.md`；不要整包加载。
## G1 问题、贡献与可证伪主张（Problem & Contribution）
- **技能**：`researchagent`、`research-paper/references/idea-agent.md`、`literature-review`（查新）、`research-council` Peirce+Avicenna+Sagan（政策/制度加 Arendt）。
- **执行**：生成候选问题/思路；写“异常/缺口 → 多个竞争解释 → 判别性预测”；明确贡献类型与边界；建立初始 claim ledger。
- **产物**：问题陈述、贡献清单、溯因卡、竞争解释、初步 `claims/claim-ledger.yaml`。
- **退出条件**：研究问题可回答/可证伪；贡献不与证据脱节；没有“体系华丽但无判别性预测”的空题。


- **选题收窄**：只有宽泛题目/主题时先走 `academic-research-suite` deep-research 的 Socratic 模式，用 3–5 个问题收敛候选 RQ；候选构思用 `brainstorming-research-ideas` 的 Diverge → Converge → Refine；收敛前不给全文大纲。
## G2 文献、数据与证据基座（Evidence Base）
- **技能**：`literature-review`、`lit-review`、`pdf-explore`、`arxiv-tools`、`research-paper/references/literature-agent.md`、`research-council` Raman+Peirce。
- **执行**：系统检索与引用核验；按 `references/paper-reading-protocol.md` 与 `templates/paper-reading-note.md` 深读核心文献（八维：领域/理论假设/设计/结果证据/批判替代/参考文献图谱/自身启发/反思）；建立文献矩阵/证据表；标注每项来源为 raw/verified/proxy/synthetic；记录冲突、撤稿与缺口；形成 `references.bib`。检索式、数据库、纳入/排除标准、筛选计数、数据提取与质量评价按 `literature-review-workflow.md` 与 `templates/lit-review-search-log.md` 记录；未实际执行时不得自称系统综述或 PRISMA。
- **产物**：`references.bib`、文献/证据矩阵、数据来源清单、测量审计初稿。
- **退出条件**：关键引用可核验；没有编造或“凑引用”；数据可得性与使用许可明确；证据缺口有解决计划。


- **文献套件与引文核验**：深度/系统综述/元分析路由 `academic-research-suite` → `ars/deep-research/WORKFLOW.md`；参考文献逐条多源核验路由 `nature-ref-verifier`，输出 Critical/Warning/Info；离线须明确标注未核验。
## G3 设计：理论、识别与测量（Design）
- **理论/结构建模**：读取 `strucmod` 及六条 `rules/`；跑 `model-reviewer`；写 `spec.md`、校准/求解/模拟设计；议会 Avicenna+Peirce+Pasteur+Raman。
- **实证/因果**：读取 `causal-copilot`；写 estimand、DAG/识别假设、混杂/泄漏检查、预注册实验契约；议会 Pasteur+Raman+Peirce（政策加 Arendt）。
- **定性/规范/跨学科**：议会 Arendt+Avicenna+Peirce+Sagan；明确立场、文本/案例证据与反例。
- **设计提示词**：按 `templates/prompt-card.md` 和 `references/prompt-engineering.md` 组装设计任务，必须写明研究问题/假设、数据与测量、识别/机制逻辑、替代方案、效度威胁、可复现与伦理约束；可参考 `references/section-blueprints.md` 的 Methods/Hypotheses 蓝图；大纲/技术路线图按 `outline-and-roadmap.md` 与 `templates/outline-alignment-matrix.md` 对齐。
- **产物**：`spec.md` 或 `design.md`、`measurement-audit.md`、`experiment-contract.yaml`、修订后的 claim ledger。
- **退出条件**：设计能回答 G1 问题；关键假设、边界、替代解释和识别/机制逻辑明确；数据/计算可行；无未处理 BLOCKER。


- **方法与数据设计（新增）**：ML/因果按 `ml-causal-workflow.md` + `templates/ml-causal-decision-brief.md`；非结构化测量按 `unstructured-data-workflow.md` + `templates/unstructured-measurement-plan.md`；网络/ABM 按 `network-abm-workflow.md`；顶刊复刻按 `replication-workflow.md` + `templates/replication-checklist.md`。不得把预测当因果、把未验证测量当变量、把 ABM 当经验预测。

- **数据与实验计划**：本地数据先走 `exploratory-data-analysis`（授权、manifest、格式边界、缺失/泄漏/异常审计）；实验执行计划可路由 `academic-research-suite` → `ars/experiment-agent/WORKFLOW.md`。
## G4 执行、分析与负结果（Execute & Analyze）
- **技能**：`OpenAI4S`、`causal-copilot`、`strucmod` 求解/模拟技能、`example-stats`、相关脚本；`research-council` Pasteur/Raman。
- **执行**：在真实数据/环境上运行；保存代码、配置、环境、seed、日志、run manifest；记录异常、失败、空结果和偏离；更新 claim ledger 的 evidence_grade、counterevidence、claim_ceiling。
- **产物**：`data/`、`code/`、`results/`、`logs/`、`negative_results.md`、`run_manifest`、结果表/图。
- **退出条件**：每个数字可追溯；结果与日志一致；复现/稳健性检查完成；负结果已登记；无真实结果的项不得标 `completed`/`validated`。


- **变量/模型/复刻执行（新增）**：ML 需保留 train/validation/test 划分、调参记录、测试集锁定与泄漏检查；非结构化变量需人工金标准/一致性/稳定性与面板匹配；网络需实体消歧与阈值敏感性；复刻需原结果—复刻结果对照表与差异诊断日志。

- **消融与执行证据**：主结果 claim_supported=yes/partial 后再用 `ablation-planner` 从审稿人视角设计组件/超参/设计消融；本地执行者评估可行性并保存运行证据；数据审计结果写入 EDA/泄漏报告。
## G5 写作、图表与叙事（Write & Visualize）
- **技能**：按语言/领域路由到 `econ-write`、`econ-writing-workflow`、`cn-top-econ-writing`、`research-paper` writing/figures agents、结构建模 `write-*`、`econ-table-figure-design`、`figure-composer`、`figure-style`、`paper-narrative`、`proofread`。
- **执行**：按 `references/section-blueprints.md` 逐节写作（B-P-M-R-C 摘要、漏斗式引言、主题式文献综述、理论/假设、方法、结果、讨论、结论）；先搭论证主线与章节功能，再用 `references/prompt-engineering.md` 的 P2 生成—批评—修订；每条定量/因果/机制主张绑定 `claim_id` 与证据；图表先行核对数据；语言精炼，无实现痕迹；引用与数字逐条核对。大纲先行与双语镜像按 `outline-and-roadmap.md`；修改、转述与自然化学术风格按 `revision-and-originality.md` 与 `templates/revision-log.md` 执行，不得以规避 AI/查重检测为目标。
- **产物**：`sections/`、`figures/`、`output/paper.md`、LaTeX/Word 源文件、修订后的 `references.bib`。
- **退出条件**：结构与贡献一致；Related Work 覆盖关键文献；方法与实现一致；图表与正文一致；claim ceiling 不被突破。


- **写作与图表专项**：ML/CV/CS 顶会可路由 `bestpaper-writing`（claim/tension/handle/headline numbers/claim map/skeleton/exemplar/figure plan）；图表/表格走 `publication-chart-skill`（选型→生成→导出→QA）；经济学/中文期刊仍用 econ/cn 写作技能。
## G6 独立审稿与议会（Independent Review）
- **技能**：`researcher-review`、`research-council`（full/standard）、`devils-advocate`、`research-paper/references/review-agent.md`、`econ-writing-workflow` 的语义 QA（适用时）。
- **执行**：先独立审稿，不互相看结论；按 `research-council/references/routing-matrix.md` 选角；可用 `references/prompt-engineering.md` 的 P2/P3 和多版本评审；记录 `lens finding`、BLOCKER/MAJOR/MINOR、证据路径、dissent 与 human decision。
- **产物**：`output/reviews/`、`output/council/<date>-<slug>/council-verdict.md`。
- **退出条件**：无未决 BLOCKER；存在 MAJOR 时须修复或降低 claim；所有关键主张经至少一个相关透镜复核；议会分歧已记录。


- **审稿与合规组合**：`academic-research-suite` reviewer（EIC/方法/领域/视角/Devil’s Advocate 五审稿人配置）、`paper-review-zh-cn`（中文审稿只读）、`check-reporting`（按研究类型选择指南，PRESENT/PARTIAL/MISSING）与 researcher-review/research-council 组合；报告规范审计不等于创新评价。
## G7 修改、rebuttal 与迭代（Revise & Rebuttal）
- **技能**：`research-paper/references/rebuttal-agent.md`、`aris`、`sibyl`、`research-council/references/conflict-resolution.md`、必要时回 G3/G4 补实验。
- **执行**：把每条审稿意见映射到 action、证据、修改位置、状态；只引用真实产物；负结果诚实回应；不得以估算数据冒充实验证据；修改后重新检查受影响主张；使用 `revision-and-originality.md` 做意义保持审计并记录 `templates/revision-log.md`。
- **产物**：`output/rebuttal.md`、`templates/review-response-matrix.md`、修订稿与更新后的 claim ledger。
- **退出条件**：每条意见都有处理；新增证据经过验证；未采纳意见有清晰、有据理由；无隐藏负结果。


- **逐条返修**：IEEE Transactions 返修路由 `ieee-transactions-review-response-engineer`，每次只处理一条意见，先证据链/实验设计/结果映射，再写回 Author Response Word；写回前备份原文件。
## G8 最终交付与渲染（Deliver）
- **技能**：`latex:latex-compile`、`pdf:pdf`、`documents:documents`、`spreadsheets:Spreadsheets`、`presentations:Presentations`、`render-paper`/`render-report`。
- **执行**：实际编译/导出并打开渲染检查；核对图表、公式、交叉引用、参考文献、作者信息/匿名要求、附录、页数与格式；完成 `final_audit.md`。
- **产物**：最终 `output/` 交付包、`final_audit.md`。
- **退出条件**：编译与渲染通过；引用/数字/声明一致性通过；没有未记录的缺失或占位；最终回复列出文件与未决风险。
- **最终专项审计（新增）**：`nature-ref-verifier` 复核参考文献；`check-reporting` 做报告规范/偏倚清单；`publication-chart-skill` 做图表 QA；与最终审计和议会判词合并。
