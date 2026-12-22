# Paper Director

**An evidence-first meta-agent for high-quality academic paper production.**

<sub>One controller · Six independent review lenses · Nine quality gates · Real delivery verification</sub>

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Codex Skills](https://img.shields.io/badge/Codex-Skills-blue.svg)
![AGENTS.md](https://img.shields.io/badge/AGENTS.md-compatible-purple.svg)
![Status](https://img.shields.io/badge/status-v1.0.0-0E7C86.svg)

[English](README.md) | [中文](README.zh-CN.md)

![Paper Director cover](assets/cover_hero.png)

## What is Paper Director?

Paper Director is a **meta-agent / orchestration skill** for academic paper production. Instead of acting as a one-shot writing assistant, it turns a research project into a stateful, auditable pipeline:

- decides which specialist skill or sub-agent should act at each stage;
- maintains project state and a claim-evidence ledger;
- enforces evidence, reproducibility, and integrity gates;
- runs independent multi-perspective review through the **Research Council**;
- produces a paper, review reports, response letters, and delivery artifacts that can actually be compiled, rendered, and checked.

It is built for Codex-compatible workflows and follows the [AGENTS.md](https://agents.md) convention.

## Why Paper Director is different

Most AI writing tools optimize for fluent prose. Paper Director optimizes for **defensible research output**:

| Common pattern | Paper Director |
|---|---|
| One model writes and grades itself | Six independent review lenses: measurement, abduction/logic, system/mechanism, skepticism/public reasoning, institutions/ethics, and experimental hygiene |
| Conclusions and evidence live in chat | Evidence-first claim ledger: each claim has evidence, counterevidence, scope, status, and a wording ceiling |
| Linear prompting; errors are repaired late | G0–G8 state machine with explicit entry/exit gates and persistent state |
| Templates are copied blindly | Prompt engineering distilled from 127 DeepSeek articles and 144 curated academic-writing articles, with integrity filtering |
| “Done” means a draft exists | Delivery requires actual compilation, rendering, citation checks, reporting checks, and a final audit |
| Tool pile with no orchestration | One controller routes specialist skills, sub-agents, and quality gates |

## Architecture

![Paper Director architecture](assets/fig1_architecture.png)

Paper Director uses four cooperating layers:

1. **Orchestration** — the Paper Director controller: state, routing, gates, conflict resolution.
2. **Capability** — specialist skills for research, modeling, empirical analysis, writing, figures, review, and delivery.
3. **Governance** — the Research Council’s six independent review lenses.
4. **Evidence** — project state, claim ledger, measurement audit, experiment contract, run records, council verdicts, and final audit.

## The G0–G8 workflow

![G0-G8 pipeline](assets/fig2_pipeline.png)

| Gate | Stage | What must be true to exit |
|---|---|---|
| G0 | Intake and scope | Goal, venue, language, deliverable, constraints are explicit |
| G1 | Problem and contribution | Research question is answerable and falsifiable; alternatives are considered |
| G2 | Literature and evidence | Key references are verified; evidence gaps have a plan |
| G3 | Theory and empirical design | Design answers the question; assumptions, estimand, and boundaries are explicit |
| G4 | Execution and analysis | Real artifacts exist; results are reproducible; negative results are recorded |
| G5 | Writing and figures | Claims align with evidence; figures match data; no implementation leakage |
| G6 | Independent review | No unresolved blocker; major issues are fixed or the claim is narrowed |
| G7 | Revision and response | Every reviewer point maps to an action or evidence-backed response |
| G8 | Final delivery | Files compile/render; citations, numbers, reporting, and formatting pass audit |

## Research Council — six independent lenses

![Research Council](assets/fig3_council.png)

| Lens | Core question | Typical artifact |
|---|---|---|
| Raman | Is measurement valid? Is the signal distinguishable from noise? | Measurement audit, evidence grade, wording ceiling |
| Peirce | Are concepts clear? What are the competing explanations and falsifiers? | Abduction card, hypothesis ledger, argument map |
| Avicenna | Is the mechanism complete? Are causal levels and boundaries clear? | Causal-level map, mechanism edge table, boundary register |
| Sagan | Is the claim overclaimed? Are counterevidence and broader impacts handled? | Claim ceiling, counterevidence list, plain-language summary |
| Arendt | Who benefits, who is absent, who is accountable? | Public judgment memo, stakeholder map, human-decision list |
| Pasteur | Do controls, leakage checks, negative results, and reproducibility pass? | Experiment contract, leakage audit, negative-results register |

Review lenses work independently on the first pass. There is no majority vote: a single evidence or ethics blocker can stop downstream progress, and genuine value conflicts are escalated to human judgment.

## Evidence and claim governance

![Evidence-claim loop](assets/fig4_evidence_loop.png)

Paper Director treats every core claim as a traceable object, not a sentence. The system maintains:

- a **claim ledger** with claim type, evidence grade, counterevidence, scope, status, and wording ceiling;
- a **measurement audit** for construct validity, anomalies, missingness, and evidence strength;
- an **experiment contract** for hypotheses, estimand, stopping rules, negative results, and run evidence;
- a **final audit** for citations, numbers, figures, reporting compliance, and delivery readiness.

Hard rules include: no fabricated data, citations, results, or review scores; every reported number must trace to an artifact; unsupported results must be marked pending or provisional; estimates cannot masquerade as experimental evidence.

## What is included in this repository

| Path | Description |
|---|---|
| skills/paper-director/ | The controller skill: G0–G8 gates, routing, templates, prompt engineering, method workflows, quality checklist |
| skills/research-council/ | The six-lens independent review layer: role cards, routing matrix, conflict-resolution protocol, templates |
| docs/ | Architecture, quickstart, dependencies, usage guide, and the Chinese introduction brochure (DOCX/PDF) |
| examples/ | Ready-to-copy AGENTS.md routing and prompt examples |
| scripts/ | One-command installation and repository validation scripts |
| assets/ | Original diagrams used in the documentation |

The core repository ships the **Paper Director controller** and **Research Council**. The reference deployment also integrates 83 specialist skills and 10 research specializations (deep research, exploratory data analysis, ablation planning, reference verification, reporting compliance, best-paper writing, publication charts, Chinese review, IEEE response, and more). Those third-party skills are **not redistributed here**; see [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md) for the recommended ecosystem and license notes.

## Quick start

### Install the core skills

Windows PowerShell:

~~~powershell
.\scripts\install.ps1
~~~

macOS / Linux:

~~~bash
bash scripts/install.sh
~~~

This copies skills/paper-director and skills/research-council into your Codex skills directory:

- Windows: %USERPROFILE%\.codex\skills\
- macOS / Linux: $HOME/.codex/skills/

You can also copy them manually into a project-local .codex/skills/ directory. Start a new Codex session after installation.

### Try it

~~~text
Use paper-director to plan a full academic paper on [your topic], targeting [journal or conference].
Available materials: [data, literature, draft, prior results].
Start with G1 and produce a research question, competing explanations, and a claim ledger before drafting.
~~~

More examples: [examples/prompts.md](examples/prompts.md).

## Modes

| Mode | Use case |
|---|---|
| full | Plan and produce a complete paper from idea to submission package |
| resume | Continue an existing project from research_state.json |
| section | Write or revise one section, abstract, or figure |
| audit | Review an existing draft, data package, model, or evidence set |
| revision | Revise a manuscript and prepare a response letter |
| replication | Replicate a target paper: decomposition, data/variables/models, comparison, discrepancy diagnosis |
| measurement | Build and validate text, image, audio, or network variables |
| delivery | Compile, render, export, and run final consistency checks |

## What users receive

- a complete manuscript or report, with figures, tables, appendices, and references;
- a traceable evidence package: claim ledger, measurement audit, run records, and final audit;
- independent review reports, revision priorities, response letters, and rebuttal support;
- compatibility with common delivery formats: Markdown, LaTeX, PDF, DOCX, XLSX, and PPTX.

## Trust and integrity

- **No fabrication:** no invented papers, authors, data, results, review scores, or model runs.
- **Traceability:** every quantitative claim maps to a data/result artifact or verified external source.
- **Independent review:** key decisions pass through separate review lenses, with dissent preserved.
- **Honest gaps:** missing data, model weights, or dependencies are marked blocked or pending, never silently fabricated.
- **Real delivery:** LaTeX compilation, PDF/DOCX rendering, citation checks, reporting checks, and final audit are part of the workflow.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Quickstart](docs/QUICKSTART.md)
- [Usage guide](docs/USAGE.md)
- [Dependencies and third-party skills](docs/DEPENDENCIES.md)
- [Chinese introduction brochure (DOCX)](docs/Paper_Director_Introduction_zh-CN.docx)
- [Chinese introduction brochure (PDF)](docs/Paper_Director_Introduction_zh-CN.pdf)
- [Example AGENTS.md](examples/AGENTS.md)
- [Example prompts](examples/prompts.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)

## 中文简介

Paper Director（论文总师）是一套以证据为核心的科研智能体编排层：用一个总控智能体管理论文生产全流程，以六透镜独立研究议会进行审查，以主张—证据账本约束每一句结论，并通过 G0–G8 质量闸门与真实编译/渲染验证交付质量。

中文用户可先阅读 [README.zh-CN.md](README.zh-CN.md) 和中文介绍册 docs/Paper_Director_Introduction_zh-CN.pdf。

## Contributing

Issues, new specialist workflows, domain adapters, and evidence templates are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

Paper Director and Research Council are released under the MIT License. Third-party skills referenced in the dependency guide remain under their own licenses; see [NOTICE.md](NOTICE.md).
