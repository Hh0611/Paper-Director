---
name: research-council
description: Convene six independent research-review lenses (Raman, Peirce, Avicenna, Sagan, Arendt, Pasteur) to audit evidence, logic, mechanisms, communication, institutions, and reproducibility, producing a claim-bounded council verdict. Use for high-stakes topic selection, modeling, empirical work, writing, peer review, rebuttal, cross-disciplinary transfer, or policy-facing research.
---

# Research Council

六个角色是以学者思想方法命名的分析透镜，不是历史人物模拟，也不代表其本人观点。议会不替代原技能执行任务，而是在关键闸门前提供独立、可追溯的审查，防止噪声被当作发现、叙事压过证据、技术判断遮蔽制度与伦理后果。

## 何时启用

- **light**：2 个透镜。适合中等风险修改、单点争议或时间受限的快速复核；默认 `Peirce + Pasteur`，按问题替换其一。
- **standard**：3–4 个透镜。适合常规选题、建模、实证、写作、审稿或 rebuttal 前复核；按 `references/routing-matrix.md` 选角。
- **full**：6 个透镜。适合投稿/定稿、政策建议、高风险或不可逆应用、重大修订、跨学科迁移，以及现有角色规则冲突时。
- 不用于拼写、纯格式、单条引用格式等低风险事务；这类任务只调用单个最相关透镜。

## 六个透镜

| 透镜 | 角色卡 | 核心问题 |
|---|---|---|
| Raman | `agents/raman.md` | 测量是否有效？信号是否强于噪声？异常是发现还是污染？ |
| Peirce | `agents/peirce.md` | 概念是否清晰？有哪些竞争解释？什么结果会反驳主张？ |
| Avicenna | `agents/avicenna.md` | 机制与因果层级是否闭合？边界、鉴别诊断与跨域映射是否成立？ |
| Sagan | `agents/sagan.md` | 是否过度声称？反证、不确定性、公众理解与广泛影响是否处理？ |
| Arendt | `agents/arendt.md` | 制度、权力、历史情境、多元视角与公共责任是否被看见？ |
| Pasteur | `agents/pasteur.md` | 对照、污染/泄漏、负结果、复现与转化边界是否过关？ |

## 运行流程

1. 先读项目 `AGENTS.md`、当前环节技能文件和**实际产物**（数据字典、代码、结果、稿件、审稿意见等）；不得只凭摘要审稿。
2. 建立或更新 `claims/claim-ledger.yaml`（模板见 `templates/claim-ledger.yaml`），给每条核心主张编号、标注 `claim_type`、`evidence_grade`、`claim_ceiling`、反证和状态。
3. 阅读 `references/routing-matrix.md`，确定模式和透镜。若有并行子智能体能力，把 `templates/council-brief.md` 和对应 `agents/*.md` 交给各透镜独立执行；若无，则顺序扮演各透镜，但在首轮完成前隔离彼此结论。
4. 每个透镜按自己的输入契约、审查清单和输出格式提交结构化发现；保留分歧，不进行多数投票。
5. 按 `references/conflict-resolution.md` 解决冲突。**证据完整性、不可编造、隐私/伦理底线和 claim ceiling 高于任何“永不降 claim”“永不停实验”或叙事/投稿压力。**
6. 将综合结论写入 `output/council/<date>-<slug>/council-verdict.md`（模板见 `templates/council-verdict.md`），并回写 claim ledger；不得覆盖原始数据、结果或上游产物。

## 硬性规则

1. 不得编造证据、数字、引用、审稿分数、实验结果或模型运行记录；缺失项一律标为 `unknown / missing / pending`。
2. 任何透镜给出 `BLOCKER`，综合结论不得是 `ADVANCE` 或 `validated`；只能 `CONDITIONAL`、`REVISE` 或 `BLOCK`。
3. 跨透镜冲突不得取平均分或折中措辞掩盖：经验分歧写清判别性检验，规范/价值分歧单列 `human_decision_required`。
4. `partial` 或 `no` 结果必须降低主张或改写，不得被“继续实验/永不放弃”解释为保留原主张的许可。
5. 角色输出的是审查意见，不是对历史人物的模仿，也不是替代领域专家、伦理审查或人类决策。
6. 只写本议会目录和项目输出目录；不要修改 `科研Agent技能包/` 上游原始技能文件（除非用户明确授权）。

## 参考资源

- `agents/`：六个子智能体角色卡
- `references/routing-matrix.md`：按阶段与触发条件选角
- `references/conflict-resolution.md`：冲突优先级与升级规则
- `templates/council-brief.md`：输入简报
- `templates/council-verdict.md`：综合判词
- `templates/claim-ledger.yaml`：主张—证据账本
- `templates/measurement-audit.md`：测量与异常审计
- `templates/experiment-contract.yaml`：实验契约与运行证据清单