# Contributing

Thanks for helping developers, architects and teams learn about meaningful AI developments.

## Scope and writing

- Keep each durable topic on its own page under the matching category. Improve an existing note rather than creating a duplicate.
- Explain the actual topic, not a generic description of its category. Cover what it is, developer and architect implications, a small experiment and important limits.
- Write original, concise explanations. Label illustrative examples and distinguish documented facts, interpretation and personal experience.
- Do not present a release announcement, benchmark or vendor claim as independent proof of production readiness.
- Keep related engineering topics only when their AI relevance is clear. Avoid promotional lists and unsupported rankings.
- Update both the root README and the category README when adding, renaming or removing a topic.

## Evidence and freshness

For new and substantially revised topic notes, use [the topic template](docs/topic-template.md). Include:

1. A `Last verified: YYYY-MM-DD` line for the date you actually checked the sources.
2. Primary project documentation, release notes, specifications or papers supporting material claims.
3. Exact release/version and announcement dates when relevant. Do not substitute the fetch date for the publication date.
4. Limitations, uncertainty and availability (preview, generally available, deprecated or experimental) when documented.

Do not mark an entire page verified after checking only one claim. If a source is unavailable or undated, say so and avoid asserting that it is a new development. Existing starter notes can be improved incrementally; they do not become verified merely because they were edited.

## Daily briefings

Use `briefings/YYYY/MM/YYYY-MM-DD.md` with a UTC date. Each selected item needs its announcement date, primary source, what changed, developer impact, architect/team impact, limitations and a linked topic note. Add the briefing to [the briefing index](briefings/README.md), newest first.

Keep briefings to at most five substantive items. Skip unchanged announcements, duplicates and news already covered by an open research PR. Do not create a briefing solely to report that nothing happened.

## Attribution and licensing

By contributing, you agree to license your original contribution under the [MIT License](LICENSE) and confirm you have the right to contribute it. Do not copy publisher prose, diagrams, tables or proprietary examples. Link to and summarize sources in your own words. Third-party assets and code require compatible licenses and attribution; do not assume that an idea being generic makes its expression public domain.

The initial catalog's Thoughtworks links are discovery references, not an endorsement, affiliation or permission to redistribute that publication. Prefer direct project sources when refining those pages.

## Pull request checklist

- [ ] Claims and dates checked against primary sources; uncertainties stated.
- [ ] Examples are illustrative or attributed; no copied protected material or secrets.
- [ ] Topic and briefing indexes updated where needed.
- [ ] No workflow, license or unrelated changes in an automated research PR.
- [ ] Run `python scripts/check_content.py` and `python -m unittest discover -s tests`.
- [ ] If editing the daily workflow, validate its YAML and the proposal-processing tests as described in [automation setup](docs/automation.md).

Human review is required for automated contributions. Review source quality and factual accuracy as well as the formatting checks; passing CI does not establish that a claim is true.
