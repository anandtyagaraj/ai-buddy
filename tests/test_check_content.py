from pathlib import Path
import tempfile
import unittest

from scripts.check_content import check_content


class ContentChecksTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("README.md", "[Topic](technology-notes/Tools/topic.md)\n")
        self.write("technology-notes/Tools/README.md", "[Topic](topic.md)\n")
        self.write("technology-notes/Tools/topic.md", "# Starter topic\n")

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_valid_starter_catalog_and_ignored_example_links(self):
        self.write(
            "docs/template.md",
            '```markdown\n[Example](missing.md)\n```\n[External](https://example.org/)\n',
        )
        self.assertEqual(check_content(self.root), [])

    def test_broken_or_escaping_local_links_fail(self):
        self.write("docs/guide.md", "[Missing](missing.md)\n[Escape](../../outside.md)\n")
        errors = check_content(self.root)
        self.assertTrue(any("missing local target" in error for error in errors))
        self.assertTrue(any("link escapes repository" in error for error in errors))

    def test_topic_must_be_in_both_indexes(self):
        self.write("README.md", "# AI Buddy\n")
        errors = check_content(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("README.md: missing topic", errors[0])

    def test_verified_note_requires_real_date_and_evidence(self):
        self.write("technology-notes/Tools/topic.md", "# Topic\nLast verified: 2027-02-30\n")
        errors = check_content(self.root)
        self.assertTrue(any("day" in error for error in errors))
        self.assertTrue(any("missing section" in error for error in errors))
        self.assertTrue(any("primary HTTPS source" in error for error in errors))

    def test_valid_verified_note(self):
        self.write(
            "technology-notes/Tools/topic.md",
            "# Topic\nLast verified: 2026-12-01\n"
            "## Short summary\nSummary.\n## What it is\nMechanism.\n"
            "## Why it matters\nImpact.\n## Small experiment\nTrial.\n"
            "## Important limits\nLimits.\n## References\n"
            "[Documentation](https://example.org/docs)\n",
        )
        self.assertEqual(check_content(self.root), [])

    def test_briefing_requires_dated_path_and_index(self):
        self.write("briefings/README.md", "# Briefings\n")
        self.write("briefings/2027/02/2027-01-01.md", "# Update\n")
        errors = check_content(self.root)
        self.assertTrue(any("expected briefings" in error for error in errors))
        self.assertTrue(any("missing briefing" in error for error in errors))

    def test_valid_indexed_briefing(self):
        self.write("briefings/README.md", "[Update](2027/01/2027-01-01.md)\n")
        self.write("briefings/2027/01/2027-01-01.md", "# Update\n")
        self.assertEqual(check_content(self.root), [])


if __name__ == "__main__":
    unittest.main()
