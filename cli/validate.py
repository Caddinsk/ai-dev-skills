#!/usr/bin/env python3
"""Validates all SKILL.md files for required YAML frontmatter, structure, and non-empty body."""

from __future__ import annotations

import sys
from pathlib import Path

from install import SKILLS_DIR, parse_frontmatter


def validate_all(skills_dir: Path = SKILLS_DIR) -> int:
    errors = 0
    checked = 0

    for child in sorted(skills_dir.iterdir()):
        if not child.is_dir():
            continue
        sf = child / "SKILL.md"
        if not sf.is_file():
            print(f"ERROR: Missing SKILL.md in {child.name}", file=sys.stderr)
            errors += 1
            continue

        text = sf.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        checked += 1

        for field in ("name", "description", "version", "tags"):
            if not meta.get(field):
                print(f"ERROR: {child.name}/SKILL.md missing required frontmatter field '{field}'", file=sys.stderr)
                errors += 1

        if meta.get("name") and meta["name"] != child.name:
            print(f"ERROR: {child.name}/SKILL.md name '{meta['name']}' does not match folder name", file=sys.stderr)
            errors += 1

        if len(text.strip()) < 250:
            print(f"ERROR: {child.name}/SKILL.md body is too short to be actionable", file=sys.stderr)
            errors += 1

    if checked == 0:
        print("ERROR: No skills found.", file=sys.stderr)
        return 1

    if errors == 0:
        print(f"OK: Validated {checked} skills with 0 errors.")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(validate_all())
