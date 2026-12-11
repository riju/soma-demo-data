# soma-demo-data

Sample workspaces and test documents for trying out **Soma** demos locally.

Clone this repository and mount any subfolder as a Soma Project (or open it in your IDE/MCP client) to reproduce the demos out of the box.

## Included Demo Packs

| Folder | Demo / Agent | What's inside |
|---|---|---|
| [`antigravity-auth-crypto-service/`](./antigravity-auth-crypto-service/README.md) | Antigravity / Local NPU MCP | Small FastAPI + pytest project with intentional vulnerabilities in `crypto_vault.py` to refactor strictly on local NPU via `soma_generate`. |
| [`doc-reviewer-packs/`](./doc-reviewer-packs/README.md) | `@doc-reviewer` + Workspace `AGENTS.md` | 5 paired document packs (lease, employment offer with Track Changes, engineering spec, B2B SaaS MSA, 6-page medical lab report) plus a custom `AGENTS.md` review playbook. |
| [`multi-domain-docs/`](./multi-domain-docs/README.md) | Financial / Multi-doc Agents | Paired 10-Q/SEC filings, spreadsheets, FOMC minutes, contracts, sprint recaps, RFC 9110, and research papers for cross-document analysis. |

## Quick Start

```bash
git clone https://github.com/riju/soma-demo-data.git
```

Then pick a folder above and follow the copy-paste prompts in its `README.md`.

## Data & Attribution Notice

- All personal, medical, legal, employment, sprint, and synthetic corporate documents in this repository are **fictional test fixtures** created solely for software demonstrations (no real PII or confidential data).
- Public third-party documents in `multi-domain-docs/` (such as RFC 9110, FOMC minutes, arXiv papers, and public financial filings) are included strictly for non-commercial demo and evaluation convenience; all rights remain with their respective authors/publishers.
