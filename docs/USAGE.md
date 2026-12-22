# Usage guide

## 1. Choose a mode

| Mode | Use when | Example request |
|---|---|---|
| full | Starting a complete paper | "Use paper-director to write a paper on X for journal Y." |
| resume | Continuing a project | "Continue from research_state.json at the current gate." |
| section | Writing or revising one part | "Rewrite the abstract using the evidence in claims/." |
| audit | Reviewing existing work | "Audit this draft and evidence package before submission." |
| revision | Addressing reviewer comments | "Prepare a revision plan, response letter, and updated draft." |
| replication | Replicating a target paper | "Replicate the main results of this paper and diagnose discrepancies." |
| measurement | Building research variables | "Create and validate a text-based variable from these documents." |
| delivery | Packaging and verification | "Compile the LaTeX/PDF/DOCX and run the final audit." |

## 2. Recommended working folders

~~~text
project/
  research_state.json
  references.bib
  sections/
  figures/
  data/
  code/
  results/
  logs/
  claims/
    claim-ledger.yaml
  output/
    council/
    reviews/
    final_audit.md
~~~

The exact folder layout can adapt to a venue or lab convention, but outputs must be saved and traceable.

## 3. Example prompts

### Full paper

~~~text
Use paper-director in full mode.
Topic: [topic]
Target venue: [venue]
Language: [English / Chinese]
Available data: [paths]
Start with G1: define the research question, competing explanations, contribution, and initial claim ledger. Do not draft the paper until G1 passes.
~~~

### Socratic scoping

~~~text
Use academic-research-suite or paper-director's Socratic scoping path.
I only have a broad topic: [topic]. Help me narrow it into 3–5 candidate research questions before producing an outline.
~~~

### Evidence audit

~~~text
Use paper-director in audit mode.
Check every quantitative claim in the draft against data/, results/, and logs/. Produce a claim ledger, list unsupported numbers, and identify missing evidence.
~~~

### Replication

~~~text
Use paper-director in replication mode.
Target paper: [citation]. Reconstruct the research question, data, variables, model, and main tables. Build a replication plan, compare results, and explain any discrepancies without tuning to the target.
~~~

### Unstructured data measurement

~~~text
Use paper-director in measurement mode.
Construct [construct] from [documents/images/audio]. Write the codebook, preprocessing plan, extraction method, human validation plan, and a measurement audit before running the analysis.
~~~

### Network / ABM

~~~text
Use paper-director to design a network analysis or ABM study.
Define nodes, edges, weights, time windows, centrality/community metrics, calibration, simulation protocol, validation, and reproducibility artifacts.
~~~

### IEEE response

~~~text
Use ieee-transactions-review-response-engineer for one review comment.
Read the LaTeX, PDF, code, and all review comments. Build the evidence chain, run only the necessary new analysis, then draft the Author Response and back up the Word file before writing.
~~~

## 4. Built-in quality gates

- **No fabrication** of papers, authors, data, results, or review scores.
- **Traceable numbers** for every quantitative claim.
- **Negative results** and failed attempts are recorded.
- **Claim ceiling**: wording cannot exceed evidence.
- **Independent review** with dissent preserved.
- **Real delivery verification**: compile, render, inspect, and audit before delivery.

## 5. Deliverables

Depending on mode, expect one or more of:

- research question / contribution brief;
- literature matrix and verified references.bib;
- model design or empirical design brief;
- claim ledger, measurement audit, experiment contract, run manifest;
- manuscript sections, tables, figures, appendices;
- council verdict and independent review reports;
- revision log, response matrix, rebuttal/response letter;
- compiled PDF/DOCX/LaTeX package and final audit.
