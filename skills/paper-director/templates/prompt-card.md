# Prompt Card（内部任务提示词卡）

- prompt_id:
- stage / gate: G0 | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8
- target skill/subagent:
- council lens (if any):
- mode: light | standard | full

## 1. Role and standard
- 角色/标准（如：目标期刊审稿人、经济史学者、结构建模审稿人）:
- 评价标准/rubric:

## 2. Task and deliverable
- 具体任务:
- 最终交付物与文件名:
- 本任务解锁的决策:

## 3. Situation and inputs
- 研究主题/目标期刊/语言/读者:
- 输入产物路径与版本:
- 关键研究问题/claim_id:
- 目标篇幅/格式:

## 4. Evidence and constraints
- 必须使用的数据/结果/文献/代码:
- 不可使用的材料或假设:
- claim_ceiling / 识别假设 / 边界:
- 缺失项如何标注（missing/unknown/pending）:

## 5. Required content
- 必须回答的问题或覆盖的维度:
- 需要生成的表/矩阵/图/清单:
- 需要比较的替代解释/版本:
- 禁止的推论或措辞:

## 6. Output format
- 结构（Markdown/表格/YAML/LaTeX/JSON）:
- 字段/表头:
- 字数/页数限制:

## 7. Self-check before return
- [ ] 每个数字/引用有来源
- [ ] 结论不超过证据与 claim ceiling
- [ ] 区分事实/解释/假设/规范判断/不确定性
- [ ] 方法与数据/设计一致
- [ ] 负结果、反例、边界已记录
- [ ] 输出格式、字数、语言符合要求
- [ ] 无编造、无“模拟结果”、无规避检测表述

## 8. Revision / escalation
- 若未通过：优先修改什么:
- 最大迭代轮数:
- 何时停止并升级人类: