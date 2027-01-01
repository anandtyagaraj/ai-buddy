from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.daily_ai_trends import apply_proposal, feed_records, index_link, validate_proposal


class DailyTrendsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.directory = Path(self.temp.name) / "input"
        self.directory.mkdir()
        self.write("README.md", "# AI Buddy\n### Techniques\n\n## License\n")
        self.write("technology-notes/Techniques/README.md", "# Techniques\n## Topics\n")
        self.write("briefings/README.md", "# Briefings\n## Briefings\n\nNo reviewed briefings yet.\n")
        self.context = {
            "date": "2027-01-01", "coverage_gaps": [],
            "sources": [{"url": "https://huggingface.co/blog/new-topic", "published_date": "2026-12-30"}],
        }
        content = (
            "# New topic\n\nLast verified: 2027-01-01\n"
            "## Short summary\nSummary.\n## What it is\nDescription.\n"
            "## Why it matters\nImplications.\n## Small experiment\nTrial.\n"
            "## Important limits\nUncertainty.\n## References\n"
            "[Primary source](https://huggingface.co/blog/new-topic)\n"
        )
        self.proposal = {
            "status": "update", "summary": "A useful change.", "reason": "",
            "items": [{
                "title": "New announcement", "announcement_date": "2026-12-30",
                "source_url": "https://huggingface.co/blog/new-topic", "what_changed": "A change.",
                "developer_impact": "A bounded implementation trial.", "architect_impact": "Integration review.",
                "limitations": "Not proven in production.", "topic_path": "technology-notes/Techniques/new-topic.md",
            }],
            "notes": [{"path": "technology-notes/Techniques/new-topic.md", "title": "New topic", "content": content}],
        }

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def save_input(self, proposal):
        for name, value in (("context.json", self.context), ("proposal.json", proposal)):
            (self.directory / name).write_text(json.dumps(value), encoding="utf-8")

    def test_feed_selects_only_dated_recent_primary_urls(self):
        data = b"""<rss><channel>
        <item><title>New</title><link>https://huggingface.co/blog/new</link><pubDate>Wed, 30 Dec 2026 00:00:00 GMT</pubDate></item>
        <item><title>Old</title><link>https://huggingface.co/blog/old</link><pubDate>Tue, 01 Dec 2026 00:00:00 GMT</pubDate></item>
        <item><title>Foreign</title><link>https://attacker.example/post</link><pubDate>Wed, 30 Dec 2026 00:00:00 GMT</pubDate></item>
        <item><title>Future</title><link>https://huggingface.co/blog/future</link><pubDate>Sun, 03 Jan 2027 00:00:00 GMT</pubDate></item>
        </channel></rss>"""
        records = feed_records(data, date(2027, 1, 1))
        self.assertEqual([record["title"] for record in records], ["New"])
        self.assertEqual(records[0]["published_date"], "2026-12-30")

    def test_rejects_fabricated_dates_urls_and_workflow_paths(self):
        cases = (
            ("item", "announcement_date", "2027-01-01"),
            ("item", "source_url", "https://huggingface.co/blog/invented"),
            ("note", "path", ".github/workflows/injected.yml"),
            ("note", "path", "technology-notes/Techniques/../../injected.md"),
        )
        for kind, field, value in cases:
            with self.subTest(kind=kind, field=field):
                proposal = deepcopy(self.proposal)
                proposal["items" if kind == "item" else "notes"][0][field] = value
                with self.assertRaises(ValueError):
                    validate_proposal(proposal, self.context, self.root)

    def test_rejects_more_than_five_items_and_unreferenced_notes(self):
        for proposal in (
            {**deepcopy(self.proposal), "items": deepcopy(self.proposal["items"]) * 6},
            {**deepcopy(self.proposal), "items": [{**self.proposal["items"][0], "topic_path": "technology-notes/Techniques/other.md"}]},
        ):
            with self.assertRaises(ValueError):
                validate_proposal(proposal, self.context, self.root)

    def test_bold_verification_label_is_normalized_but_wrong_date_fails(self):
        proposal = deepcopy(self.proposal)
        proposal["notes"][0]["content"] = proposal["notes"][0]["content"].replace(
            "Last verified: 2027-01-01", "**Last verified:** 2027-01-01",
        )
        notes = validate_proposal(proposal, self.context, self.root)
        self.assertIn("\nLast verified: 2027-01-01\n", notes[0]["content"])
        proposal["notes"][0]["content"] = proposal["notes"][0]["content"].replace(
            "2027-01-01", "2026-12-31",
        )
        with self.assertRaisesRegex(ValueError, "verification date"):
            validate_proposal(proposal, self.context, self.root)

    @patch("scripts.daily_ai_trends.research_pr_open", return_value=False)
    @patch.dict("os.environ", {"GITHUB_REPOSITORY": "owner/repo"})
    def test_valid_update_renders_briefing_and_both_indexes(self, _):
        self.save_input(self.proposal)
        apply_proposal(self.root, self.directory)
        briefing = (self.root / "briefings/2027/01/2027-01-01.md").read_text()
        self.assertIn("Announcement date: 2026-12-30", briefing)
        self.assertIn("../../../technology-notes/Techniques/new-topic.md", briefing)
        self.assertIn("[New topic](technology-notes/Techniques/new-topic.md)", (self.root / "README.md").read_text())
        self.assertIn("[New topic](new-topic.md)", (self.root / "technology-notes/Techniques/README.md").read_text())
        self.assertNotIn("No reviewed briefings yet", (self.root / "briefings/README.md").read_text())
        self.assertTrue((self.directory / "pr-body.md").is_file())

    @patch("scripts.daily_ai_trends.research_pr_open", return_value=False)
    @patch.dict("os.environ", {"GITHUB_REPOSITORY": "owner/repo"})
    def test_noop_makes_no_changes_but_blocked_is_an_error(self, _):
        original = (self.root / "README.md").read_text()
        for status in ("noop", "blocked"):
            self.save_input({"status": status, "summary": "", "reason": "No sufficient news.", "items": [], "notes": []})
            if status == "blocked":
                with self.assertRaisesRegex(ValueError, "blocked research"):
                    apply_proposal(self.root, self.directory)
            else:
                apply_proposal(self.root, self.directory)
        self.assertEqual((self.root / "README.md").read_text(), original)
        self.assertFalse((self.root / "briefings/2027").exists())

    def test_index_insertion_is_scoped_idempotent_and_handles_eof(self):
        text = "## Topics\n- [Alpha](alpha.md)\n- [Zulu](zulu.md)"
        result = index_link(text, "## Topics", "Beta", "beta.md")
        self.assertLess(result.index("[Beta]"), result.index("[Zulu]"))
        self.assertEqual(index_link(result, "## Topics", "Beta", "beta.md"), result)
        self.assertIn("zulu.md)\n- [Zzz]", index_link(text, "## Topics", "Zzz", "zzz.md"))


if __name__ == "__main__":
    unittest.main()
