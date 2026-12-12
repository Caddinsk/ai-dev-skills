#!/usr/bin/env python3
"""Universal zero-dependency installer for ai-dev-skills across Claude Code, Antigravity, Cursor, Codex, and Windsurf."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

AGENT_TARGETS: Dict[str, Tuple[Path, str]] = {
    "antigravity": (Path.home() / ".gemini" / "antigravity" / "skills", "skill_dir"),
    "claude": (Path.home() / ".claude" / "skills", "skill_dir"),
    "codex": (Path.home() / ".codex" / "skills", "skill_dir"),
    "cursor": (Path.cwd() / ".cursor" / "rules", "mdc"),
    "windsurf": (Path.cwd() / ".windsurf" / "rules", "md"),
}


def parse_frontmatter(md_text: str) -> Dict[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", md_text, re.DOTALL)
    if not m:
        return {}
    meta: Dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def discover_skills(skills_dir: Path = SKILLS_DIR) -> List[Dict[str, str]]:
    found: List[Dict[str, str]] = []
    if not skills_dir.is_dir():
        return found
    for child in sorted(skills_dir.iterdir()):
        skill_file = child / "SKILL.md"
        if child.is_dir() and skill_file.is_file():
            meta = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
            found.append(
                {
                    "id": child.name,
                    "name": meta.get("name", child.name),
                    "description": meta.get("description", ""),
                    "version": meta.get("version", "1.0.0"),
                    "path": str(skill_file),
                }
            )
    return found


def install_skills(
    agent: str,
    skill_ids: List[str],
    target_override: Path | None = None,
    skills_dir: Path = SKILLS_DIR,
) -> List[Path]:
    if agent not in AGENT_TARGETS:
        raise ValueError(f"Unsupported agent '{agent}'. Choose from: {', '.join(sorted(AGENT_TARGETS))}")

    default_dir, mode = AGENT_TARGETS[agent]
    dest_root = (target_override or default_dir).expanduser().resolve()
    dest_root.mkdir(parents=True, exist_ok=True)

    available = {s["id"]: Path(s["path"]) for s in discover_skills(skills_dir)}
    installed: List[Path] = []

    for sid in skill_ids:
        if sid not in available:
            raise ValueError(f"Unknown skill '{sid}'. Available: {', '.join(sorted(available))}")
        src_file = available[sid]

        if mode == "skill_dir":
            out_dir = dest_root / sid
            out_dir.mkdir(parents=True, exist_ok=True)
            out_file = out_dir / "SKILL.md"
            shutil.copy2(src_file, out_file)
            installed.append(out_file)
        elif mode == "mdc":
            out_file = dest_root / f"{sid}.mdc"
            shutil.copy2(src_file, out_file)
            installed.append(out_file)
        else:
            out_file = dest_root / f"{sid}.md"
            shutil.copy2(src_file, out_file)
            installed.append(out_file)

    return installed


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install production AI Agent Skills into Claude Code, Antigravity, Cursor, Codex, or Windsurf.")
    parser.add_argument("--list", action="store_true", help="List all available skills")
    parser.add_argument("--agent", choices=sorted(AGENT_TARGETS.keys()), help="Target coding agent")
    parser.add_argument("--all", action="store_true", help="Install all skills")
    parser.add_argument("--skill", nargs="+", default=[], help="Specific skill IDs to install")
    parser.add_argument("--dest", type=Path, default=None, help="Optional custom destination directory")
    args = parser.parse_args(argv)

    skills = discover_skills()
    if args.list:
        print(f"\n  ai-dev-skills ({len(skills)} available)\n  " + "-" * 56)
        for s in skills:
            print(f"  - {s['id']:<20} {s['description']}")
        print()
        return 0

    if not args.agent:
        parser.error("Specify --agent <antigravity|claude|codex|cursor|windsurf> or --list.")

    selected = [s["id"] for s in skills] if args.all else args.skill
    if not selected:
        parser.error("Specify --all or --skill <id ...>.")

    installed = install_skills(args.agent, selected, target_override=args.dest)
    for path in installed:
        print(f"  Installed -> {path}")
    print(f"\nDone! Installed {len(installed)} skill(s) for {args.agent}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
