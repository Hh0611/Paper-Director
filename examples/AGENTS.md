# AGENTS.md — Research Project Entry

This project uses the Paper Director workflow.

## Installed core skills

- paper-director — controller for G0–G8 paper production, state, gates, and delivery.
- research-council — six-lens independent abstract review.

## Routing

1. For full papers, major revisions, submission packages, or audit requests, start with paper-director.
2. Select the minimum required mode: full, resume, section, audit, revision, replication, measurement, or delivery.
3. Read the relevant reference file before acting. Do not load the entire skill ecosystem at once.
4. Every core claim must be recorded in claims/claim-ledger.yaml with evidence, counterevidence, scope, status, and wording ceiling.
5. High-impact decisions must pass the relevant Research Council lenses before downstream work continues.

## Non-negotiable rules

- No fabricated papers, authors, data, results, citations, model runs, or review scores.
- Every quantitative claim must trace to a data/result artifact or verified external source.
- Missing data or dependencies must be marked pending/blocked.
- Independent blockers cannot be overridden by writing pressure or deadline.
- Final delivery requires actual compilation, rendering, and audit.

## Working folders

~~~text
research_state.json
references.bib
sections/
figures/
data/
code/
results/
logs/
claims/
output/
~~~
