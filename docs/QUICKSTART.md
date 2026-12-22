# Quickstart

## Requirements

- Codex or another tool that supports Agent Skills (a folder with SKILL.md) and AGENTS.md routing.
- Git is optional for installation; required if you want to clone/update the repository.
- Optional specialist skills, Python tools, LaTeX, LibreOffice/Word, and data libraries are only needed when a workflow calls them.

## 1. Clone or download

~~~bash
git clone https://github.com/<your-account>/paper-director.git
cd paper-director
~~~

## 2. Install the core skills

### Windows PowerShell

~~~powershell
.\scripts\install.ps1
~~~

### macOS / Linux

~~~bash
bash scripts/install.sh
~~~

By default, the scripts copy:

- skills/paper-director
- skills/research-council

into your Codex user skill directory:

- Windows: %USERPROFILE%\.codex\skills\
- macOS / Linux: $HOME/.codex/skills/

Optional flags let you install into a project-local folder or another destination; run the script help text for details.

## 3. Start a new session

Open a new Codex session in your research project. Confirm the skills are visible:

~~~text
List the installed skills relevant to paper-director.
~~~

## 4. Install optional specialist skills

Paper Director works with a broad ecosystem of specialist skills, but they are intentionally not bundled here. See [DEPENDENCIES.md](DEPENDENCIES.md) for recommended categories and license notes.

If you only need the core behavior, start without optional skills. Paper Director will mark missing capabilities rather than pretending they exist.

## 5. First prompt

~~~text
Use paper-director for a full paper project.
Topic: [research topic]
Target venue: [journal or conference]
Language: [English / Chinese]
Available materials: [data paths, literature, draft, prior results]
Start at G1. Produce a research question, competing explanations, a claim ledger, and a proposed G0–G8 plan.
~~~

## 6. Continue an existing project

~~~text
Use paper-director in resume mode.
Read research_state.json and continue from the current gate. Do not redo completed stages unless evidence is stale.
~~~

## 7. Verify the repository

~~~bash
python scripts/validate_repo.py
~~~

This checks the core skill structure, frontmatter, required files, JSON templates, and basic path integrity.

## Troubleshooting

- **Skill not discovered:** restart Codex or check that the folder contains SKILL.md and is directly under .codex/skills/.
- **Missing specialist skill:** install it separately or continue with the core controller; missing skills are marked pending.
- **Missing Python/LaTeX/Word:** the workflow will still plan and write Markdown, but it will not claim that code, PDFs, or Word files were produced.
- **Privacy:** keep raw data and credentials local; do not paste secrets into prompts.
