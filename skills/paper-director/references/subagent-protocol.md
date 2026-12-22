# Subagent & Council Protocol

## 1. 子智能体的角色

`paper-director` 是单一控制者；具体审查和执行由以下子智能体/角色承担：

- **议会六透镜**（`../research-council/agents/`）：Raman、Peirce、Avicenna、Sagan、Arendt、Pasteur。
- **research-paper 管线 Agent**（`../research-paper/references/`）：`idea-agent.md`、`literature-agent.md`、`method-agent.md`、`experiment-agent.md`、`writing-agent.md`、`figures-agent.md`、`review-agent.md`、`rebuttal-agent.md`。
- **结构建模审稿 Agent**（`../strucmod/agents/`）：`model-reviewer.md`、`math-reviewer.md`、`numerics-reviewer.md`、`code-reviewer.md`、`pedagogy-reviewer.md`、`paper-reviewer.md`、`verifier.md`。
- **Agon Agent**（`../aris/agents/`）：`idea-creator`、`idea-refiner`、`idea-reviewer`、`deep-lit-reader`、`proposal-refiner`、`proposal-reviewer`、`experiment-scientist`、`experiment-coder`、`experiment-screener`、`experiment-reviewer`、`experiment-auditor`、`env-validator`。
- **经济学多智能体角色**（`../econ-writing-workflow-multiagent/references/agent_roles.md`）：Controller、Input Audit、Argument Logic、Table/Figure、Literature Coverage、Evidence/Claim Strength 等。
- **专门审稿技能**：`researcher-review`（DeepReviewer/CycleReviewer 提示词级模拟）、`devils-advocate`（反方拷问）。

## 2. 独立性规则

1. 每个透镜/审稿 Agent 首轮只读原始产物与自己的角色卡，不读其他透镜的结论。
2. 并行可用时同时派发；不可并行时顺序执行，但先写完各自首轮发现再综合。
3. 控制者不得把自己的偏好伪装成“所有审稿人一致意见”；保留 `dissent_log`。
4. 任何 `BLOCKER` 优先于多数意见；不得用平均分或折中措辞掩盖价值/证据冲突。
5. 无模型权重/GPU 时，`researcher-review` 只能标记为“提示词级模拟评审”，不得伪造模型分数或运行记录。

## 3. 输入包（Council Brief）

每次派发子智能体时给最小但充分的输入包，使用 `../research-council/templates/council-brief.md`：

- 当前阶段 G0–G8 与模式（light/standard/full）；
- 待审产物路径与版本/哈希；
- 核心 claim 列表与当前 `claim_ceiling`；
- 数据/代码/结果/日志路径；
- 已知异常、负结果、冲突与缺失项；
- 目标期刊/用途、受众、伦理/制度背景；
- 期望的输出格式与截止范围。

禁止只给“结论摘要”或让子智能体凭空猜原始材料。

## 4. 输出与综合

每个子智能体返回：

- `verdict`（PASS/HOLD/FAIL/BLOCK 或各自角色格式）；
- 带证据路径的 `findings`；
- `required_checks` / `closure_condition`；
- `escalation`；
- `dissent`（若与其他角色可能冲突）。

控制者按 `../research-council/references/conflict-resolution.md` 综合，写入 `council-verdict.md` 与 `research_state.json`。不覆盖上游原始产物，不把审查意见直接改写成已发生的事实。

## 5. 上下文预算与文件交接

- 每个子智能体只读与自己职责相关的文件；需要全文时只读相关章节/表格/日志，不把整库塞入上下文。
- 传递大文件时写临时 handoff 文件到 `output/handoffs/`，在 prompt 中给路径、摘要和读取范围。
- 每次 handoff 记录：来源角色、目标角色、输入版本/哈希、未决问题、期望输出。
- 控制者维护 `research_state.json`，不依赖聊天记忆续跑。

## 6. 升级给人类的情形

- 目标/贡献方向存在互斥选择，且会改变全文结构；
- 需要新增数据采集、付费 API、GPU、外部模型或伦理审批；
- 规范/价值冲突无法由证据解决；
- 发现重大不可逆风险、隐私/合规问题或潜在造假；
- 子智能体给出无法调和的 `BLOCKER`。

升级时给出 2–3 个明确选项、推荐项、代价与不做决定的后果。

## 7. AI科研技能包中的多智能体协议

- **academic-research-suite**：deep-research 13 个角色、academic-paper 12 个角色、academic-paper-reviewer 7 个角色、academic-pipeline 5 个角色、experiment-agent 2 个角色。先读 WORKFLOW.md 与当前阶段 agent 文件；角色输出写入 handoff，不绕过控制者。
- **审稿人配置**：academic-paper-reviewer 先由 field_analyst 生成 5 类审稿人配置（EIC/方法/领域/视角/Devil’s Advocate），用户确认后独立并行首轮，再综合；任何两角色首轮不得互相污染。
- **完整性闸门**：academic-pipeline 的 integrity_verification_agent 在 pre-review 与 final-check 两处独立验证；必须检查 7 类 AI 研究失败模式，任何 SUSPECTED 或关键证据不足即可阻断，不能静默通过。
- **Socratic 收窄**：research_question_agent、research_architect_agent、devils_advocate_agent 先确认研究问题/方法/范围；RQ 未收敛前不进入大纲与全文写作。
- **消融规划**：ablation-planner 的二级 Agent 只从审稿人视角提出消融方案；本地执行者确认 feasibility 与 compute，再运行；方案与实际结果分开记录。
- **中文审稿**：paper-review-zh-cn 默认只读，按方法/领域/轮次叠加层审阅；输出为 review memo，不自动改稿。
- **IEEE 返修**：ieee-transactions-review-response-engineer 每次只处理一条意见；先阅读 LaTeX/PDF/代码/全部 review comments，再建立证据链、实验/结果映射与 Author Response；写回 Word 必须备份原文件。
- **统一冲突规则**：所有新技能的 BLOCKER/完整性失败/证据不足均优先于写作或投稿压力；与议会冲突按 `../research-council/references/conflict-resolution.md` 处理。