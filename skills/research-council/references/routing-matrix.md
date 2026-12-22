# Routing Matrix

议会不替代各环节原技能；它在原技能之前设定证据/主张边界，或在原技能之后做独立复核。默认先按阶段选主导透镜，再按触发条件补充。

## 按环节

| 环节 | 现有入口 | 主导透镜 | 常规补充 | 必查产物 |
|---|---|---|---|---|
| 01 选题与问题定义 | ResearchAgent / `researchagent` / `research-paper` 的 idea 阶段 | Peirce | Avicenna, Sagan；涉及制度/政策加 Arendt | 溯因卡、竞争假设、利益相关者、claim ceiling |
| 02 文献与数据 | OpenAI4S / `literature-review` / `pdf-explore` | Raman | Peirce, Pasteur | 测量审计、证据等级、来源与数据谱系 |
| 03 理论建模 | `strucmod` 及结构建模各原子技能 | Avicenna | Peirce, Pasteur, Raman, Sagan | 因果层级表、机制边表、边界登记、数值闸门 |
| 04 实证分析 | `causal-copilot` / Causal-Copilot assets | Pasteur | Raman, Peirce, Sagan；政策解释加 Arendt | estimand 契约、泄漏审计、异常账本、替代解释 |
| 05 图表与写作 | `research-paper` / research-paper-pipeline | Sagan | Peirce, Avicenna, Raman；规范含义加 Arendt | claim-strength audit、图表—数据一致性、公众摘要 |
| 06 独立审稿 | `researcher-review` / DeepReviewer / CycleReviewer | 全议会或按争议选 3–4 席 | 依据稿件风险补足 | 独立发现、反证、少数异议、修改清单 |
| 07 迭代定稿 | `aris` / `sibyl` / Agon | Peirce + Pasteur + Sagan | Avicenna；制度/政策加 Arendt；测量争议加 Raman | 负结果登记、claim ceiling、再实验/收窄决定 |

## 按触发条件

| 触发 | 必须考虑 | 典型动作 |
|---|---|---|
| 异常值、漂移、反转、极端观测 | Raman + Peirce + Pasteur | 建立异常账本；禁止自动删点；做影响分析、负对照和敏感性分析 |
| 负结果 / partial / no | Pasteur + Sagan + Peirce | 记录负结果价值；收窄或重写主张；设计判决性检验；不得用更多调参掩盖 |
| 强正结果、因果或机制主张 | Sagan + Peirce + Pasteur | 检查替代解释、反证、混杂、识别假设与措辞上限 |
| 政策、制度、群体分配、公共资源 | Arendt + Avicenna + Sagan | 制度—历史备忘录；区分估计、政策选择与价值判断；记录受影响者 |
| 跨学科或跨域迁移 | Avicenna + Peirce + Pasteur | 写明目标不变量、假设同构、失效条件与外部验证 |
| 投稿/rebuttal/最终定稿 | full council | 六席独立复核；任何 BLOCKER 不得放行；保留少数异议 |
| 角色规则与证据冲突 | 议会主席 + 相关透镜 | 按 `conflict-resolution.md` 的优先级裁决并记录 |

## 模式建议

- **light**：单点争议或低风险修订，2 席。
- **standard**：常规阶段闸门，3–4 席。
- **full**：高风险、最终交付、重大修改或存在未决规范冲突，6 席。