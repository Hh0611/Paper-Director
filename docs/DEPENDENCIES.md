# Dependencies and optional specialist skills

Paper Director is a controller layer. The core repository is intentionally small and ships only:

- skills/paper-director
- skills/research-council

The broader capability matrix used in the reference deployment comes from external, third-party skills. They are **not redistributed in this repository**. Install only what you need, inspect each upstream license, and keep the original license and attribution files with any copied skill.

## 1. Core runtime

| Component | Required? | Notes |
|---|---|---|
| Codex or Agent Skills-compatible runtime | Yes | The skills are discovered from a folder containing SKILL.md |
| Git | Optional | For cloning and updating this repository |
| Python 3.11+ | Optional | Required by several validation, EDA, and scripting tools |
| LaTeX distribution | Optional | Needed for LaTeX compilation and PDF output |
| LibreOffice or Microsoft Word | Optional | Needed for DOCX rendering and visual QA |
| Pandoc | Optional | Useful for Markdown/DOCX/LaTeX conversion workflows |

Paper Director must never pretend that missing runtime dependencies were executed. Missing artifacts are marked pending or blocked.

## 2. Recommended specialist skill categories

The reference deployment integrates skills across these categories. You can install public upstream projects yourself and route to them through AGENTS.md.

| Category | Representative capabilities | Examples of upstream skills / projects |
|---|---|---|
| Research suite and Socratic scoping | Deep research, systematic review, paper drafting, simulation review, revision, experiment planning | academic-research-suite / ARS-Codex; brainstorming-research-ideas |
| Data and experiment design | Local EDA, missingness/leakage audit, outlier and transformation sensitivity, ablation planning | exploratory-data-analysis; ablation-planner |
| Literature and reporting compliance | Reference verification, reporting guidelines, risk-of-bias checklists | nature-ref-verifier; check-reporting |
| Writing and figures | ML/CV best-paper writing style, publication-quality figures and tables | bestpaper-writing; publication-chart-skill |
| Review and response | Chinese multi-layer review, IEEE Transactions response engineering | paper-review-zh-cn; ieee-transactions-review-response-engineer |
| Economics and social-science writing | Economics writing workflows, Chinese top-journal style, table/figure design | econ-write; econ-writing-workflow; cn-top-econ-writing; econ-table-figure-design |
| Structural modeling | DSGE/CGE/HA modeling, calibration, steady state, simulation, verification | structural-modeling-for-economists |
| Causal and empirical analysis | Causal discovery, causal inference, robustness, reports | causal-copilot |
| Literature/data research and code execution | Multi-source literature review, PDF exploration, data analysis, visualization | OpenAI4S skills and tools |
| Full paper pipeline and review | Idea-to-paper pipeline, simulated review, rebuttal | research-paper-pipeline; Researcher |
| Iteration and research factory | Idea/proposal/experiment loops, audits, debates | Agon / aris / sibyl |

## 3. Upstream projects used in the author's reference environment

### 3.1 Seven-stage research pack

- JinheonBaek/ResearchAgent — no LICENSE file in the packaged snapshot; confirm authorization before redistribution.
- OpenAI4S/OpenAI4S (upstream PKU-YuanGroup/OpenAI4S) — MIT.
- ALLBLUEUK/structural-modeling-for-economists — MIT.
- dbmi-pitt/Causal-Copilot (upstream Lancelot39/Causal-Copilot) — README states MIT, but no standalone LICENSE file in the snapshot; confirm before redistribution.
- SGloria/research-paper-pipeline — MIT.
- zhu-minjun/Researcher — custom CycleResearcher-License; commercial use requires review.
- AutoResearch-Factory/Agon — MIT.

### 3.2 Ten research specialist skills

| Skill | Upstream / source | License note |
|---|---|---|
| academic-research-suite | M-24rjgc/research-workbench (ARS-Codex adapter) | MIT |
| brainstorming-research-ideas | Public skill registry (Orchestra Research) | MIT |
| exploratory-data-analysis | K-Dense-AI/scientific-agent-skills | MIT |
| ablation-planner | wanshuiyin/Auto-claude-code-research-in-sleep | MIT |
| nature-ref-verifier | Yuan1z0825/nature-skills | Apache-2.0 |
| check-reporting | Aperivue/medsci-skills | MIT |
| bestpaper-writing | shangliy/VeriLoop | MIT |
| publication-chart-skill | Galaxy-Dawn/claude-scholar | MIT |
| paper-review-zh-cn | WenyuChiou/academic-writing-skills | MIT |
| ieee-transactions-review-response-engineer | whiteMo0623/ieee-transactions-review-response-engineer | No LICENSE file in the snapshot; confirm before redistribution |

## 4. How to install optional skills

1. Obtain the upstream project from its official repository.
2. Read its LICENSE, README, SKILL.md, and dependency notes.
3. Copy the skill folder — including references/, scripts/, assets/, agents/, and templates/ — into a Codex skill directory:
   - user-level: ~/.codex/skills/<skill-name>/
   - project-level: <project>/.codex/skills/<skill-name>/
4. Keep the skill's SKILL.md frontmatter name and folder name consistent. For the IEEE response skill, the internal name is ieee-transactions-review-response-engineer, so use that folder name.
5. Restart or open a new Codex session and confirm the skill appears.

## 5. Safety and licensing checklist

- Do not commit third-party skills, model weights, datasets, or commercial course materials to this repository without permission.
- Preserve upstream LICENSE / NOTICE / attribution files when copying skills.
- Do not use skills with missing or custom licenses commercially without legal review.
- Never put API keys, tokens, private data, or credentials in prompts, repositories, or logs.
- If a dependency is unavailable, mark the task blocked/pending; do not fabricate execution or results.

## 6. Optional Python packages commonly needed by specialist workflows

Depending on the workflows you enable:

- data: pandas, numpy, scipy, scikit-learn, statsmodels, pyarrow
- ML/causal: lightgbm, xgboost, econml, dowhy, causal-learn
- text/NLP: jieba, nltk, sentence-transformers, transformers, gensim, bertopic
- charts: matplotlib, seaborn, plotly, python-docx, openpyxl, python-pptx
- rendering: tectonic or TeX Live, LibreOffice or Microsoft Word

Install only packages required by the active workflow and record versions in your project environment.
