# AI科研技能包（10 项技能）：安装、拆解与融合报告

来源目录：D:\论文写作\AI科研技能包
安装位置：C:\Users\Hong\.codex\skills\
安装日期：2026-12-21

## 1. 安装概况

- 10 个标准 Codex Skill、5 个科研类别、457 个文件，全部与源目录逐文件哈希一致。
- 10 个技能均通过 Codex 技能发现校验；`ieee-response` 的内部 name 为 `ieee-transactions-review-response-engineer`，安装目录采用该合法 name。
- 侧车资源完整保留：references / scripts / assets / agents / templates / ars 等。

## 2. 技能清单与融合定位

| 技能（安装名） | 类别 | 核心能力 | Paper Director 路由 | 边界 |
|---|---|---|---|---|
| academic-research-suite | 选题与调研 | ARS-Codex：deep-research、academic-paper、academic-paper-reviewer、academic-pipeline、experiment-agent；含 12/13/7/5 等角色与工作流 | G0–G8 全流程专业引擎；G1 Socratic 收窄；G2 深度/系统综述；G5 论文起草；G6 多视角审稿；G7 修改；G3/G4 实验计划 | 通过 `SKILL.md` → 对应 `WORKFLOW.md` 渐进读取，不一次加载 270 文件；与控制者状态去重 |
| brainstorming-research-ideas | 选题与调研 | 10 个选题构思框架；Diverge → Converge → Refine | G1 选题构思与候选排序 | 只产生候选，不是证据；需查新与可行性验证 |
| exploratory-data-analysis | 数据与实验设计 | 本地科学文件探索、缺失/泄漏审计、异常/变换敏感性、EDA 报告 | G2/G3/G4 数据审计；与 Raman/Pasteur 联合 | 未知格式 fail closed；核心 CLI 需 Python 3.11+；不能替代因果设计 |
| ablation-planner | 数据与实验设计 | 主结果通过后从审稿人视角设计组件/超参/设计消融，本地执行者评估可行性 | G4 结果后、G6 审稿前补消融 | 需主结果 claim_supported=yes/partial；只规划，不伪造运行结果 |
| nature-ref-verifier | 文献与报告合规核对 | 多源交叉核验作者/标题/年份/卷期/页码/DOI，输出 Critical/Warning/Info | G2 引文核验、G6/G8 最终引用审计 | 需外部数据源；离线标明无法核验，不得编造验证结论 |
| check-reporting | 文献与报告合规核对 | 49 项报告规范/偏倚工具逐项审计，PRESENT/PARTIAL/MISSING | G6 合规审查、G8 最终审计 | 是报告规范核对，不是学术批评；按研究类型选指南 |
| bestpaper-writing | 写作与图表 | CVPR/ICCV/NeurIPS 获奖论文风格的标题/摘要/引言/方法/实验/配图 | G5 ML/CV/CS 论文写作与图规划 | 语料偏 ML/CV 顶会；经济学/中文期刊需改用 econ/cn 技能 |
| publication-chart-skill | 写作与图表 | 出版级图/表：选型、pubfig/pubtab、LaTeX 表、导出、QA、修订 | G5/G8 图表生成与最终 QA | 需明确工具链/依赖；缺依赖 fail transparently |
| paper-review-zh-cn | 审稿与返修回复 | 渐进式方法/领域/轮次/审稿人叠加层中文审稿 | G6 中文稿件审阅、轮次回归检查 | 默认只读；未授权不得改稿；是审稿检视，不替代数据核验 |
| ieee-transactions-review-response-engineer | 审稿与返修回复 | IEEE Transactions 单条意见的证据链、实验设计、结果映射、Author Response Word 写回 | G7 审稿回复（逐条处理） | 每次只处理一条意见；写回前备份 Word；仓库未标注 LICENSE，分发前核对 |

## 3. 从 academic-research-suite 提取的关键机制

- **Paper Topic Scoping Override**：用户只说“想写某主题/题目”而未给出清晰、可回答的研究问题时，先进入 deep-research 的 Socratic 模式，用 3–5 个收窄问题收敛候选 RQ，不立即给大纲/全文。
- **10 阶段学术流水线**：Research → Write → Integrity (pre-review) → Review → Revise → Re-Review → Re-Re-Revise → Final Integrity → Finalize → Process Summary。
- **完整性协议**：5 阶段引用/主张核查 + 7 类 AI 研究失败模式（实现 bug、引用幻觉、结果幻觉、捷径依赖、bug 当洞见、方法虚构、早期 frame-lock）。
- **审稿配置**：先做领域/范式/期刊层级分析，生成 5 类审稿人配置（Journal-Fit/EIC、Methodology、Domain、Perspective、Devil’s Advocate），再独立并行审稿并综合。
- **写作质量**：每个 claim 需引用或自有数据支持；正文引用与参考文献零孤儿；双语摘要独立撰写而非机械翻译；强制 Data Availability、Ethics、CRediT、COI、Funding、Limitations、AI-use reporting。
- **模式化执行**：full / outline-only / revision / abstract-only / lit-review / format-convert / citation-check / plan / revision-coach / disclosure / rebuttal-audit 等模式按意图路由。

## 4. Paper Director 的融合规则

1. **paper-director 仍是唯一总控**；ARS 作为专业引擎/工作流集合，不替代 paper-director 的项目状态、claim ledger 与六透镜议会。
2. X 光式读取：先读技能 `SKILL.md`，再按需读其指定 `WORKFLOW.md`/agent/reference/template；禁止一次性把 270 个文件加载进上下文。
3. G1 若用户只有模糊题目：先进入 ARS `deep-research` Socratic 收窄；可结合 brainstorming-research-ideas 的 Diverge/Converge/Refine；收敛后再建立 claim ledger。
4. G2：深度调研/系统综述/元分析路由到 academic-research-suite → deep-research/WORKFLOW.md；引用审计优先 nature-ref-verifier；文献深读仍用 paper-reading-protocol。
5. G3/G4：数据文件先做 exploratory-data-analysis 的授权、manifest、格式边界、缺失/泄漏审计；ML/因果按 ml-causal-workflow；实验计划可路由 experiment-agent；消融只有在主结果 claim_supported=yes/partial 后才路由 ablation-planner。
6. G5：ML/CV/CS 顶会论文可路由 bestpaper-writing（claim, tension, handle, headline numbers, claim map, skeleton, exemplars, figure plan）；图表/表格路由 publication-chart-skill；经济学/中文期刊写作仍用 econ-write/econ-writing-workflow/cn-top-econ-writing。
7. G6：稿件审查可组合 academic-research-suite 的 academic-paper-reviewer（5 审稿人配置 + Devil’s Advocate）、paper-review-zh-cn（中文/多领域叠加层）、researcher-review 与 research-council；任何重大风险/未通过完整性检查不得放行。
8. G6/G8：按研究类型运行 check-reporting 选择合适指南（如 STROBE/CONSORT/STARD/TRIPOD+AI/PRISMA/QUADAS 等），逐项标 PRESENT/PARTIAL/MISSING；不得把报告规范审计冒充学术创新评价。
9. G7：IEEE Transactions 返修可路由 ieee-transactions-review-response-engineer；每次只处理一条意见，先建立证据链与实验方案，再写回 Author Response Word（写前备份）。
10. G8：最终引用审计用 nature-ref-verifier；最终图表 QA 用 publication-chart-skill；最终完整性/合规检查纳入 paper-director quality-checklist 与 council verdict。

## 5. 必须保留的边界与风险

- `academic-research-suite` 体量大、模式和角色多；不把“角色数量”当作质量本身，按阶段选择最小工作流。
- `exploratory-data-analysis` 对未知格式 fail closed；不得为了跑通而猜测格式或把未授权文件发送到网络。
- `check-reporting` 的 PRESENT/PARTIAL/MISSING 不是“论文好坏评分”，不能替代方法学审稿。
- `nature-ref-verifier` 的外部核验结果需保留查询日期/来源；离线时明确标注未核验。
- `bestpaper-writing` 语料偏 ML/CV 顶会，迁移到经济学/中文期刊前必须改用目标 venue 规范，不能照搬叙事套路。
- `paper-review-zh-cn` 默认只读，未经授权不得改稿；审查意见需证据定位。
- `ieee-transactions-review-response-engineer` 每次只处理一条意见；不得编造补充实验或结果映射；写回 Word 前备份原文件；其仓库未标注 LICENSE，对外分发前核对。
- 所有新技能生成的结果仍受 paper-director 的统一质量红线约束：不编造、不夸大、不跳过验证、不把建议当事实。