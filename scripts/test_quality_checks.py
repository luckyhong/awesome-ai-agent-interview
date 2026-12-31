"""Regression tests for the new mechanical gates; run with the standard library."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from check_pilot import PILOT, ROOT, check
from validate_format import parse_frontmatter, validate_file, validate_frontmatter


class QualityChecks(unittest.TestCase):
    def test_metadata_validation(self):
        valid = """---
id: TST-001
volume: 地基卷
evidence_level: official
verified_at: 2026-12-31
half_life_days: 90
difficulty: 2
asked_in_interviews: 0
---
"""
        self.assertEqual(validate_frontmatter(valid), [])
        for old, new in [
            ("2026-12-31", "2026-02-30"),
            ("half_life_days: 90", "half_life_days: 0"),
            ("asked_in_interviews: 0", "asked_in_interviews: -1"),
            ("difficulty: 2", "difficulty: 9"),
            ("asked_in_interviews: 0", "asked_in_interviews: 0\nlab: labs/missing/lab.py"),
        ]:
            with self.subTest(new=new):
                self.assertTrue(validate_frontmatter(valid.replace(old, new)))

    def test_missing_pitfalls_section(self):
        source = ROOT / "questions/03-agent-fundamentals/07-what-is-an-agent.md"
        with TemporaryDirectory() as temporary:
            target = Path(temporary) / "question.md"
            target.write_text(source.read_text().replace("## 常见踩坑", "## 附注"))
            self.assertTrue(any("常见踩坑" in error for error in validate_file(target)))

    def test_pilot_language_consistency(self):
        # Copy the repository's small read-only fixture. In this scratch copy,
        # introduce a stale translation date and wrong-locale diagram.
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for directory in ("questions", "questions-en", "labs", "assets", "docs"):
                shutil.copytree(ROOT / directory, root / directory, ignore=shutil.ignore_patterns("__pycache__"))
            self.assertEqual(check(root), [])
            rel = next(rel for rel, v in PILOT.items() if v == "agt-002-agent-loop")
            p = root / "questions-en" / rel
            text = p.read_text()
            date = parse_frontmatter(text)["verified_at"]
            p.write_text(text.replace(f"verified_at: {date}", "verified_at: 2000-01-01")
                         .replace("assets/diagrams/en/agt-002-agent-loop.png", "assets/diagrams/agt-002-agent-loop.png")
                         .replace("**L3 (verification):**", "**Further discussion:**"))
            errors = check(root)
            self.assertTrue(any("verified_at" in error for error in errors), errors)
            self.assertTrue(any("wrong en diagram locale" in error for error in errors), errors)
            self.assertTrue(any("missing en L3" in error for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
