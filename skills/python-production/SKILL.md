---
name: python-production
description: Modern Python 3.10+ engineering standards emphasizing stdlib-first design, type annotations, safe file/subprocess handling, and fast tests.
version: 1.0.0
tags: [python, typing, backend, cli]
---

# Production Python Skill

Build maintainable, fast, dependency-light Python 3.10+ software.

## Guidelines
- **Stdlib First:** Prefer `pathlib`, `dataclasses`, `sqlite3`, `argparse`, `json`, `urllib`, and `unittest` before adding heavy third-party packages.
- **Explicit Type Hints:** Annotate function signatures and return types (`from __future__ import annotations`); use `dataclass` for structured payloads.
- **Resource & Subprocess Safety:** Always use context managers (`with`), explicit `encoding="utf-8"`, and list-form `subprocess.run([...], check=True)` (never `shell=True` with untrusted input).
- **Deterministic Tests:** Use `tempfile.TemporaryDirectory()` and `:memory:` SQLite databases so tests run cleanly anywhere with zero side effects.
