# Contributing

Thanks for improving Paper Director.

## Good contributions

- new evidence templates or quality-gate checklists;
- new domain adapters that preserve the controller/reviewer architecture;
- new specialist workflows that state inputs, outputs, failure modes, and license boundaries;
- bug fixes in installation/validation scripts;
- clearer documentation and examples.

## Before opening a pull request

1. Open an issue or start a discussion for substantial changes.
2. Keep third-party content out of the repository unless its license explicitly permits redistribution and attribution is included.
3. Do not commit API keys, tokens, private data, model weights, or large datasets.
4. Run:

~~~bash
python scripts/validate_repo.py
~~~

5. Update documentation when you add or change a skill, gate, mode, or artifact.
6. Keep claims evidence-based: do not advertise capabilities that the repository does not provide.

## Style

- Keep SKILL.md discoverable: a short description and clear trigger conditions.
- Prefer explicit inputs, outputs, stop conditions, and failure behavior.
- Use progressive disclosure: put long procedures in references/ and reusable artifacts in templates/.
- Preserve existing license and attribution notices.
