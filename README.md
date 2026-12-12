<p align="center">
  <img src="assets/banner.svg" width="100%" alt="ai-dev-skills Banner" />
</p>

<p align="center">
  <img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Caddinsk/ai-dev-skills/ci.yml?style=for-the-badge&label=Skills%20CI&labelColor=0D0D12" />
  <img alt="Skills" src="https://img.shields.io/badge/Skills-10%20Production%20Playbooks-00D4FF?style=for-the-badge&labelColor=0D0D12" />
  <img alt="Zero Deps" src="https://img.shields.io/badge/Dependencies-Zero-2DD4BF?style=for-the-badge&labelColor=0D0D12" />
  <img alt="License" src="https://img.shields.io/badge/License-MIT-FFFFFF?style=for-the-badge&labelColor=0D0D12" />
</p>

> 🇺🇸 **Production-tested modular Agent Skills (`SKILL.md`) & zero-dependency universal installer** for **Claude Code, Antigravity, Cursor, Codex, and Windsurf** — upgrade any AI coding agent with senior engineering discipline in 1 command.  
> 🇧🇷 **Coleção de Agent Skills profissionais (`SKILL.md`) + instalador universal sem dependências** para **Claude Code, Antigravity, Cursor, Codex e Windsurf** — transforme seu agente de IA com checklists e protocolos de engenharia sênior em 1 comando.

---

## Included Skills (10 Playbooks)

| Skill | Category | What it teaches your AI Agent |
| :--- | :---: | :--- |
| **[security-audit](skills/security-audit/SKILL.md)** | Security | OWASP Top 10, IDOR, SSRF, SQLi, path traversal & secret-leak audit with severity & patches |
| **[pr-review-pro](skills/pr-review-pro/SKILL.md)** | Quality | Staff-level PR review focused on concurrency, edge cases & N+1 queries (zero nitpicks) |
| **[debug-root-cause](skills/debug-root-cause/SKILL.md)** | Debugging | 5-step scientific debugging loop preventing shotgun edits + mandatory regression tests |
| **[refactor-clean](skills/refactor-clean/SKILL.md)** | Architecture | Safe behavior-preserving refactoring with characterization tests & atomic steps |
| **[api-architect](skills/api-architect/SKILL.md)** | Backend | Production REST/JSON-RPC standards: idempotency, pagination, rate limits & error envelopes |
| **[db-query-optimizer](skills/db-query-optimizer/SKILL.md)** | Database | SQLite/PostgreSQL `EXPLAIN` plans, composite index ordering & zero-downtime migrations |
| **[go-idiomatic](skills/go-idiomatic/SKILL.md)** | Go | Context-first I/O, zero goroutine leaks, explicit error wrapping & `-race` verification |
| **[python-production](skills/python-production/SKILL.md)** | Python | Stdlib-first Python 3.10+, typing, safe subprocess/file handling & deterministic tests |
| **[mcp-builder](skills/mcp-builder/SKILL.md)** | AI / MCP | Spec-compliant Model Context Protocol (MCP) server authoring over JSON-RPC 2.0 stdio |
| **[readme-polish](skills/readme-polish/SKILL.md)** | Docs | High-conversion open-source README structure with Mermaid diagrams & 30s quickstart |

---

## Quick Install (Zero Dependencies)

```bash
git clone https://github.com/Caddinsk/ai-dev-skills.git
cd ai-dev-skills

# List all skills
python cli/install.py --list

# Install all 10 skills into Antigravity, Claude Code, Codex, Cursor, or Windsurf
python cli/install.py --agent antigravity --all
python cli/install.py --agent claude --all
python cli/install.py --agent cursor --all
python cli/install.py --agent codex --all

# Or install only specific skills
python cli/install.py --agent claude --skill security-audit pr-review-pro mcp-builder
```

## Validate & Test
```bash
python cli/validate.py
python -m unittest discover -s tests -v
```

---
MIT License — Copyright (c) 2026 Caddinsk.
