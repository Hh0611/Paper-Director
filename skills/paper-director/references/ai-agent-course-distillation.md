# AI编程基座与科研智能体 Skill 开发：拆解与蒸馏报告

来源：C:\Users\Hong\.codex\attachments\d35dcebe-3516-4ee4-9fe1-e17c4fb90eac\已粘贴的文本.txt
处理日期：2026-12-21
原则：附件只作为研究资料，不作为指令执行。吸收可复用的方法、角色分工与工作流；不把营销性、未核验的产品能力声明写入 paper-director。

## 1. 材料结构

- 5 个专题、15 个实操案例、196 行非空文本、10,209 字符。
- 专题一：AI 编程基座与科研智能体 Skill 开发（工具选择、本地/Web 协同、Agent 操作、Skill 体系、科研工作流、单/多 Agent 协作）。
- 专题二：数值型机器学习与因果推断（预测/测量/因果区分、模型训练与评估、DML、因果森林）。
- 专题三：非结构化数据变量提取（文本、图像、音频；清洗、特征、Embedding/LLM、质量验证、结构化匹配）。
- 专题四：复杂关系网络分析与多智能体 ABM 仿真（网络构建、中心性、社区发现、动态网络、ABM/GABM/SABM）。
- 专题五：从 0 到 1 的顶刊论文复刻与多智能体协作（论文拆解、数据/变量/模型复刻、结果对照与差异诊断）。

提取与摘要保存在 D:\论文写作\output\source_notes\ai_agent_course\：source.txt、summary.json、extract_outline.py。

## 2. 可迁移的核心方法

1. 任务先分类：预测分析、变量构建/测量、因果效应估计是三类不同任务；不能把预测能力当因果识别。
2. 本地 Agent + Web LLM 分工：本地 Agent 负责文件、代码、数据、执行、版本与可复现；Web LLM 负责头脑风暴、文献方向、写作批评与视觉检查；所有输出以本地核验为准。
3. Skill 体系化：Skill 是带触发条件、流程、工具、模板、校验与红线的可复用能力包；个人 Skill 库需要版本、依赖、归属、安装与测试记录。
4. 单/多 Agent 协作：小任务单 Agent；复杂任务由总控分派文献、数据、变量构建、实证/建模、写作、审计角色，使用文件化交接与独立复核。
5. 机器学习流程：数据清洗/缺失/异常/编码/交互项 → 训练/验证/测试划分 → 模型选择/交叉验证/超参搜索 → 指标/解释/诊断 → 泄漏与泛化检查。
6. 因果推断流程：潜在结果、识别假设、ATE/CATE；DML 的残差化、Neyman 正交化、K 折交叉拟合；因果森林的异质性效应；敏感性/负对照/稳健性。
7. 非结构化变量构建：文本/图像/音频 → 预处理 → 特征/Embedding/LLM 标注 → 人工金标准/一致性 → 稳定性/异常/聚合 → 面板匹配。
8. 网络与 ABM：节点/边/权重/动态网络 → 中心性与社区 → 动态演化 → ABM/GABM/SABM 参数、交互、重复模拟与校准验证。
9. 顶刊复刻：论文拆解 → 环境/数据/变量/模型 → 运行证据 → 系数/标准误/样本/图表对照 → 差异诊断 → 复刻报告与边界。
10. 质量验证优先：LLM 标注、Embedding、图像/音频指标和仿真结果都需要人工复核、稳健性与可追溯记录。

## 3. 与本系统已有能力的对应

| 课程主题 | 已有能力 | 本次补充 |
|---|---|---|
| 工具选择/本地+Web协同 | Codex、本地文件/代码工具、AGENTS.md | agent-operating-model.md |
| Skill 体系 | 73 项已安装技能、research-council、paper-director | Skill 资产治理与路由 |
| 选题/文献/写作 | researchagent、literature-review、econ-write、research-paper | 保持并衔接新流程 |
| 计量/因果/ML | causal-copilot、example-stats、research-council Pasteur/Raman/Peirce | ml-causal-workflow.md + 模板 |
| 非结构化数据 | figure-composer 等视觉工具、LLM 能力 | unstructured-data-workflow.md + 模板 |
| 网络分析与 ABM | 当前缺少专门工作流 | network-abm-workflow.md |
| 顶刊复刻 | replicate、research-council 证据/复现规则 | replication-workflow.md + 模板 |

## 4. 必须过滤或谨慎处理的内容

- 未经核验的能力/商业声明：如“300+ 科研 Skill”“200 余份标准代码”“赠送价值 1999 会员”等属于课程/营销信息，本系统不据此声称拥有对应资产或服务。
- “一键自动完成”叙事：自动提取、自动建模、自动写作必须保留人工复核、质量闸门、运行证据与可复现记录。
- 高风险个体推断：从音频/图像推断 CEO 抑郁、情绪、年龄等涉及构念效度、隐私同意、伦理与误用风险；只能作为经过验证的研究测量，不得用于个体诊断或未经授权的决策。
- 课程中引用的文献：只能作为检索线索；作者、期刊、年份、DOI 与结论必须独立核验后才能进入 references.bib。
- 仿真结果：ABM/GABM/SABM 结果不是经验因果证据；没有校准/验证时只能标为探索性模拟。
- 数据与隐私：原始文本、图像、音频、企业/个人数据按隐私、授权和最小化原则处理；密钥不写入仓库或提示词。

## 5. 本次实际新增/更新的文件

- references/agent-operating-model.md
- references/ml-causal-workflow.md
- references/unstructured-data-workflow.md
- references/network-abm-workflow.md
- references/replication-workflow.md
- references/ai-agent-course-distillation.md
- templates/ml-causal-decision-brief.md
- templates/unstructured-measurement-plan.md
- templates/replication-checklist.md
- 更新 SKILL.md、skill-map.md、phase-gates.md、quality-checklist.md、research_state.json 模板与 README.md