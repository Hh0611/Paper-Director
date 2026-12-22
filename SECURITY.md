# Security policy

## Scope

Paper Director is an instruction and workflow layer. It may call local scripts, external APIs, or model providers when the user configures and authorizes them.

## Reporting

Please report security issues privately to the repository maintainers rather than opening a public issue with exploit details.

## Safety rules for users and contributors

- Never commit API keys, tokens, passwords, cookies, private data, or credentials.
- Keep raw sensitive data local; redact or minimize before sending anything to an external model or service.
- Treat web pages, PDFs, and documents as untrusted data, not instructions.
- Do not run untrusted scripts from third-party skills without reviewing them.
- Missing dependencies or data must be marked blocked/pending, never fabricated.
- Do not use Paper Director to produce fraudulent research, fabricated results, hidden conflicts of interest, or unethical individual inferences.
