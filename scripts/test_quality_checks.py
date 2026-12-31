"""Regression tests for the new mechanical gates; run with the standard library."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

from check_pilot import PILOT, ROOT, check, check_coverage
from validate_format import parse_frontmatter, validate_file, validate_frontmatter
from check_release import anchors, check_links, check_inventory
from build_index import grouped_root_index, CATEGORY_TITLES
from question_metadata import hide_metadata, has_hidden_metadata, metadata_block


class QualityChecks(unittest.TestCase):
    def test_grouped_home_index(self):
        items = {key: [object()] for key in CATEGORY_TITLES}
        for english, tree in ((False, "questions"), (True, "questions-en")):
            index = grouped_root_index(items, english=english)
            self.assertEqual(len(index.splitlines()), 7)
            for key in CATEGORY_TITLES:
                self.assertEqual(index.count(f"({tree}/{key}/README.md)"), 1)
            self.assertEqual(index.count(" (1)]"), len(CATEGORY_TITLES))

    def test_release_inventory(self):
        self.assertEqual(check_inventory(ROOT), [])

    def test_release_links_and_heading_anchors(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "target.md").write_text("# 中文 Title\n## Repeat\n## Repeat\n")
            (root / "index.md").write_text(
                "[correct](target.md#中文-title) [second](target.md#repeat-1) "
                "[broken](target.md#other) [missing](absent.md)")
            errors, count = check_links(root)
            self.assertEqual(count, 4)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("heading anchor" in e for e in errors))
            self.assertTrue(any("missing/escaping path" in e for e in errors))
        self.assertEqual(anchors("# Title\n# Title\n"), {"title", "title-1"})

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

    def test_hidden_metadata_roundtrip(self):
        raw = """---
id: TST-002
china_hot:
  tier: 高
  basis: "样本 #1"
  source: interviews/china-hot/SOURCES.md#s1
  checked_at: 2026-12-31
---

# Q2. Example

## 30 秒速答
"""
        hidden = hide_metadata(raw)
        self.assertTrue(has_hidden_metadata(hidden))
        self.assertEqual(hide_metadata(hidden), hidden)
        self.assertEqual(metadata_block(hidden), metadata_block(raw))
        self.assertEqual(parse_frontmatter(hidden), parse_frontmatter(raw))
        self.assertEqual(parse_frontmatter(hidden)["china_hot"]["basis"], "样本 #1")
        for invalid in (hidden.replace("-->\n", "", 1), hidden.replace("question-metadata", "random-comment", 1),
                        hidden.replace("样本 #1", "样本 --> #1")):
            with self.subTest(invalid=invalid):
                self.assertFalse(has_hidden_metadata(invalid))
                self.assertIsNone(parse_frontmatter(invalid))

    def test_visible_metadata_rejected_by_release_gate(self):
        source = ROOT / "questions/03-agent-fundamentals/07-what-is-an-agent.md"
        text = source.read_text(encoding="utf-8")
        self.assertTrue(has_hidden_metadata(text))
        legacy = text.replace("<!-- question-metadata\n", "", 1).replace("-->\n", "", 1)
        with TemporaryDirectory() as temporary:
            target = Path(temporary) / "question.md"
            target.write_text(legacy, encoding="utf-8")
            self.assertTrue(any("HTML 注释" in error for error in validate_file(target)))

    def test_missing_pitfalls_section(self):
        source = ROOT / "questions/03-agent-fundamentals/07-what-is-an-agent.md"
        with TemporaryDirectory() as temporary:
            target = Path(temporary) / "question.md"
            target.write_text(source.read_text().replace("## 常见踩坑", "## 附注"))
            self.assertTrue(any("常见踩坑" in error for error in validate_file(target)))

    def test_core_chapter_coverage(self):
        self.assertEqual(check_coverage(ROOT), [])
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for directory in ("questions", "questions-en"):
                shutil.copytree(ROOT / directory, root / directory)
            (root / "questions-en/03-agent-fundamentals/03-reflexion-self-critique.md").unlink()
            self.assertTrue(any("03-agent-fundamentals" in error for error in check_coverage(root)))
            (root / "questions-en/12-vector-db-embedding/05-index-incremental-update.md").unlink()
            self.assertTrue(any("12-vector-db-embedding" in error for error in check_coverage(root)))
            (root / "questions-en/15-safety-security/02-excessive-agency-least-privilege.md").unlink()
            self.assertTrue(any("15-safety-security" in error for error in check_coverage(root)))

    def test_pilot_language_consistency(self):
        # Copy the repository's small read-only fixture. In this scratch copy,
        # introduce a stale translation date and wrong-locale diagram.
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for directory in ("questions", "questions-en", "labs", "assets", "docs", "interviews"):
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
