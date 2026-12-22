# Architecture

Paper Director is a controller layer on top of specialist research skills. It does not replace domain tools; it decides which tool should act, what evidence is required, when a gate is passed, and what must be recorded.

![Four-layer architecture](../assets/fig1_architecture.png)

## 1. Four cooperating layers

| Layer | Responsibility | Representative artifacts |
|---|---|---|
| Orchestration | Route tasks, maintain state, enforce gates, resolve conflicts | research_state.json, project brief |
| Capability | Execute specialist research, modeling, empirical, writing, figure, and review tasks | literature matrix, model spec, code, results, sections, figures |
| Governance | Independent six-lens review and claim-strength control | council verdict, dissent log, claim ceiling |
| Evidence | Make every important claim traceable and reproducible | claim ledger, measurement audit, experiment contract, run records, final audit |

## 2. State machine: G0–G8

![G0-G8 pipeline](../assets/fig2_pipeline.png)

| Gate | Stage | Inputs | Outputs | Exit criterion |
|---|---|---|---|---|
| G0 | Intake and scope | User request, existing files, target venue | project brief, research_state.json | Goal, language, deliverable, constraints are explicit |
| G1 | Problem and contribution | Domain context, seed papers, prior work | RQ, contribution, abduction card, competing explanations | RQ is answerable and falsifiable; no empty claim |
| G2 | Literature and evidence | Search strategy, sources, reference metadata | literature matrix, verified bibliography, gap map | Key citations verified; gaps have a plan |
| G3 | Design | RQ, theory, data constraints, venue norms | model spec or design brief, estimand/measurement plan, experiment contract | Design answers the RQ; assumptions and boundaries explicit |
| G4 | Execution and analysis | Data, code, environment, experiment contract | code, logs, results, figures, run manifest, negative results | Numbers trace to artifacts; reproducibility checks pass |
| G5 | Writing and figures | Evidence, claim ledger, section blueprints | sections, publication-ready figures/tables, draft | Claim-evidence alignment; no implementation leakage |
| G6 | Independent review | Draft, evidence package, review lenses | review reports, council verdict, blockers/dissent | No unresolved blocker; major issues fixed or claim narrowed |
| G7 | Revision and response | Reviews, revision plan, new evidence | revised draft, response matrix, rebuttal/response letter | Every point maps to an action or evidence-backed response |
| G8 | Final delivery | Final draft, assets, compliance reports | compiled PDF/DOCX, audit report, submission package | Compile/render pass; citations, numbers, reporting, formatting pass |

A failed gate returns to the relevant upstream stage. Paper Director never hides an upstream gap with prose.

## 3. Research Council

![Research Council](../assets/fig3_council.png)

The council provides six independent perspectives:

- **Raman** — measurement validity, signal-to-noise, anomaly interpretation, source independence.
- **Peirce** — abduction, conceptual clarity, competing hypotheses, argument structure, fallibilism.
- **Avicenna** — system architecture, causal hierarchy, mechanism closure, boundaries, cross-domain transfer.
- **Sagan** — skepticism, alternative explanations, evidence balance, uncertainty communication, broader impact.
- **Arendt** — institutions, power, historical context, plural perspectives, ethics, accountability.
- **Pasteur** — controls, confounding/leakage, reproducibility, negative results, translation.

Conflict resolution is not majority voting. Precedence is: integrity and safety > evidence and reproducibility > claim calibration > method norms > venue/narrative preferences. Any blocker can stop downstream progress; normative conflicts go to human decision.

## 4. Evidence-first claim governance

![Evidence-claim loop](../assets/fig4_evidence_loop.png)

Every core claim is represented in the claim ledger:

- claim_id and statement;
- claim type: descriptive, predictive, causal, mechanistic, or normative;
- evidence grade and supporting evidence paths;
- counterevidence and alternative explanations;
- scope, assumptions, and boundaries;
- status: active, weakened, defeated, superseded, or blocked;
- wording ceiling: the strongest wording currently allowed.

The evidence package also includes measurement audits, experiment contracts, run records, anomaly ledgers, and final audits. If a claim has no supporting artifact, it must be marked pending or blocked.

## 5. Prompt engineering layer

Prompt engineering is a protocol, not a loose collection of templates:

- eight-block prompt skeleton: role/standard, task/deliverable, context/input, evidence/constraints, required content, output format, self-check, revision/escalation;
- reusable modes: structured draft, generator-critic-reviser, council review, file-based chaining, matrix synthesis, option set, iterative constraint tightening, bilingual mirror;
- section blueprints for title, abstract, introduction, literature review, theory/hypotheses, methods, results, discussion, conclusion, cover letter, rebuttal, and proposals.

High-risk prompts are filtered: no simulated data presented as results, no AI/plagiarism-detection evasion, no unsupported strengthening of claims, and no fabricated references.

## 6. Repository boundaries

This repository ships the original controller and council layers. Specialist third-party skills are external dependencies with their own licenses. See [DEPENDENCIES.md](DEPENDENCIES.md) and [NOTICE.md](../NOTICE.md).
