# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| `main` branch (latest) | Yes |
| All other branches | No |

Only the current `main` branch receives security fixes. There are no versioned releases
at this time -- the repo follows a rolling-release model.

## Reporting a Vulnerability

**Do NOT open a public GitHub issue for security vulnerabilities.**

Report via one of these private channels:

1. **Email**: [financeiro@gatoaocubo3.com](mailto:financeiro@gatoaocubo3.com)
2. **GitHub Private Reporting**: use the "Report a vulnerability" button on the
   [Security Advisories](https://github.com/GatoaoCubo/cex/security/advisories) page

### What to include

- Description of the vulnerability
- Steps to reproduce (or a proof of concept)
- Affected files or components
- Your assessment of severity (low / medium / high / critical)

### Response timeline

| Step | Timeline |
|------|----------|
| Acknowledgment of report | Within 72 hours |
| Initial assessment | Within 1 week |
| Fix or mitigation plan | Within 2 weeks |
| Public disclosure (if applicable) | After fix is merged |

## What Qualifies as a Security Issue

CEXAI is a **local knowledge system**, not a hosted service. It processes your files on
your machine using your LLM credentials. There is no user database, no authentication
server, and no customer data. The security scope is **code integrity and supply chain**.

### In scope (report privately)

- **Arbitrary code execution** via crafted artifacts, tool inputs, or builder ISOs
- **Command injection** through user-supplied strings passed to shell commands
- **Path traversal** in any `cex_*.py` tool (reading/writing outside the repository)
- **Secret leakage**: API keys, tokens, or credentials accidentally committed or logged
- **Supply chain**: compromised dependencies in `requirements.txt` or `requirements-llm.txt`
- **Pre-commit hook bypass** that allows malicious content to merge
- **Privilege escalation** between nucleus permission scopes
- **MCP security policy violations**: mutations via read-only MCP connections

### Out of scope (use GitHub Issues)

- Quality gate failures or low artifact scores
- LLM hallucinations or incorrect artifact content (expected behavior for AI systems)
- CLI tool crashes, error handling, or UX issues
- Feature requests or missing validation
- Documentation errors
- Issues in third-party LLM runtimes (Claude, GPT, Gemini, Ollama) -- report to the provider
- Anything requiring physical access to the machine running CEX

If you are unsure whether something is a security issue or a regular bug, err on the
side of caution and report it privately. We would rather triage a false positive than
miss a real vulnerability.

## Primary Attack Surface

| Component | Risk |
|-----------|------|
| `_tools/` (Python CLI tools) | Execute shell commands, file I/O |
| `boot/` (PowerShell launchers) | Spawn LLM processes with system access |
| `_spawn/` (dispatch scripts) | Orchestrate parallel processes |
| `cex_sdk/` (SDK modules) | Python library imported by tools |
| MCP server integrations | External service interaction |

## Security-Relevant Configuration

| Component | Purpose |
|-----------|---------|
| `_tools/cex_hooks.py` | Pre-commit validation gates |
| `_tools/cex_sanitize.py` | ASCII-only enforcement for executable code |
| `.claude/nucleus-settings/` | Scoped permissions per nucleus |
| `.cex/config/preflight_sources.yaml` | MCP provider access controls |
| `_docs/specs/spec_mcp_security_policy.md` | MCP read-only policy for N07 |
| `.gitignore` | Ensures secrets and runtime state are excluded |

## Disclosure Policy

This project follows coordinated disclosure:

1. Reporter submits privately via email or GitHub
2. We acknowledge and assess within 72 hours
3. We develop and test a fix
4. Fix is merged to `main`
5. We credit the reporter (unless anonymity is requested)
6. Public advisory is published via GitHub Security Advisories if warranted

We target a 90-day disclosure window. If a fix takes longer, we may extend the window
when the risk of immediate public disclosure exceeds the risk of delay.

## Bug Bounty

There is no formal bug bounty program at this time. CEXAI is an open-source project
under the MIT license. We gratefully credit all security reporters in release notes
and the GitHub Security Advisory.

## Audit History

- **2026-04-27** — First public CodeQL scan after v1.0.0 release. 100 alerts triaged across 4 tiers (1 critical fixed, 11 medium fixed, 6 high audited+fixed, 71 high false-positives bulk-dismissed with documented reasoning). See [.github/SECURITY_TRIAGE.md](.github/SECURITY_TRIAGE.md) for the full triage log and re-triage protocol for future scans.
