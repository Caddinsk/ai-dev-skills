import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cli"))
from install import discover_skills, install_skills  # noqa: E402
from validate import validate_all  # noqa: E402


class SkillsKitTests(unittest.TestCase):
    def test_validate_all_skills_pass(self) -> None:
        self.assertEqual(validate_all(), 0)

    def test_discover_returns_10_skills(self) -> None:
        skills = discover_skills()
        self.assertEqual(len(skills), 10)
        ids = {s["id"] for s in skills}
        self.assertIn("security-audit", ids)
        self.assertIn("mcp-builder", ids)
        self.assertIn("pr-review-pro", ids)

    def test_install_for_claude_and_cursor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            claude_out = install_skills("claude", ["security-audit", "mcp-builder"], target_override=root / "claude")
            self.assertEqual(len(claude_out), 2)
            self.assertTrue((root / "claude" / "security-audit" / "SKILL.md").is_file())

            cursor_out = install_skills("cursor", ["pr-review-pro"], target_override=root / "cursor")
            self.assertEqual(len(cursor_out), 1)
            self.assertTrue((root / "cursor" / "pr-review-pro.mdc").is_file())


if __name__ == "__main__":
    unittest.main()
