# Example prompts

## Full paper

~~~text
Use paper-director in full mode.
Topic: [topic]
Target venue: [journal or conference]
Language: [English / Chinese]
Available materials: [data paths, literature, draft, prior results]
Start at G1. Produce a research question, competing explanations, a claim ledger, and a G0–G8 plan before drafting.
~~~

## Resume

~~~text
Use paper-director in resume mode.
Read research_state.json and continue from the current gate. Do not redo completed stages unless artifacts are stale or inconsistent.
~~~

## Pre-submission audit

~~~text
Use paper-director in audit mode.
Check every quantitative claim in the draft against data/, results/, and logs/. Produce a claim ledger, list unsupported numbers, identify missing evidence, and run a full Research Council review.
~~~

## Review response

~~~text
Use paper-director in revision mode.
Read the reviews and manuscript. Build a response matrix, identify evidence gaps, run only necessary additional analysis, and produce a revised draft plus response letter.
~~~

## Replication

~~~text
Use paper-director in replication mode.
Target paper: [citation].
Decompose the research question, data, variables, model, and main tables. Build a replication checklist, compare original vs replicated results, diagnose discrepancies, and do not tune to the target.
~~~

## Measurement

~~~text
Use paper-director in measurement mode.
Construct [construct] from [text / images / audio]. Write the codebook, preprocessing plan, extraction method, human-validation plan, and measurement audit before running the analysis.
~~~
