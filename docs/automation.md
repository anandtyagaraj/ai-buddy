# Daily Copilot research

## Design

The [daily workflow](../.github/workflows/daily-ai-trends.yml) runs at **06:17 UTC** (11:47 IST) or by manual dispatch on the default branch. GitHub can delay scheduled runs. Only one run executes at a time, and a pending `[AI trends]` PR or an already-merged briefing for today skips research.

The pipeline has two separate jobs:

1. **Research:** a read-only job retrieves dated primary-source announcements and relevant article text. Native GitHub Copilot CLI **1.0.129**, using `--model auto`, receives public evidence and indexes in an empty temporary directory. It has no available tools, denies shell/read/write/memory/URL access, disables built-in MCPs and custom instructions, and can only return a JSON proposal. The inference secret is available only to this CLI step.
2. **Publish:** a separate job checks the proposal against retrieved URLs/dates, validates allowed topic paths and metadata, renders the briefing, updates indexes and runs the content validator. It can write repository contents and create one PR using `GITHUB_TOKEN`. It never executes model output, approves reviews or merges.

Only topic Markdown, topic indexes and briefings can be generated. Changes are limited to **15 files and 100 KB of generated content**, with at most five news items and five topic notes. Unknown fields, invented source dates/URLs, invalid paths, missing evidence and validation errors fail explicitly. A valid quiet day produces no PR; blocked research is a failure, not a quiet day.

The research and publish jobs have 15-minute and 5-minute timeouts respectively. Model-generated content still needs human fact-checking. Tool denial and output validation reduce risk; they do not guarantee that an explanation is accurate.

## Why native Copilot?

Live tests with gh-aw **v1.4.8** initially failed with automatic routing `no_route`, then with `502 model_fallback_exhausted` on explicit model pins. The proxy advertised models that the native CLI rejected as unavailable. [Upstream issue #95089](https://github.com/github/gh-aw/issues/95089) reports a similar API-proxy failure on Copilot Free; that report is not proof of this account's plan or a confirmed root cause.

The same secret subsequently passed a tool-free native CLI test with `--model auto`. The daily pipeline therefore uses that verified native selection path instead of the failing proxy. It does not disable the Agentic Workflows firewall or give an unrestricted agent repository credentials: the former proxy-based workflow and generated lock were removed, and the native agent has no tools.

The [manual Copilot access check](../.github/workflows/copilot-access-check.yml) remains available to distinguish basic inference access from collection, proposal-validation and PR-publication failures. It has no repository checkout or write permissions and may consume a Copilot request.

## Activate or configure a fork

The repository is published at [anandtyagaraj/ai-buddy](https://github.com/anandtyagaraj/ai-buddy). Forks require their own setup:

1. Enable GitHub Actions and publish the workflow to the default branch.
2. Add an Actions secret named `COPILOT_GITHUB_TOKEN`: a fine-grained PAT owned by the personal account with Copilot access and **Account permissions > Copilot Requests: Read**. No repository write permissions are needed on this inference token. Do not copy `gh auth token`, use an OAuth token or commit the value.
3. Under **Settings > Actions > General > Workflow permissions**, enable **Allow GitHub Actions to create and approve pull requests**. GitHub combines these permissions in one setting, but this workflow only creates PRs. Keep the default Actions token read-only; only the separate publish job requests write permissions.
4. Review Copilot entitlement, model availability, quotas, billing and organization policy. A public repository does not make inference free. Enable research only for public content you are authorized to send to Copilot.
5. Run **Copilot access check**, then **Daily AI trends** on the default branch. A completed inference check does not establish that collection and publication work; verify the daily run and its actual PR or justified noop.
6. Fact-check, review and merge the PR yourself. Protect the default branch with a PR/review rule and do not enable auto-merge for the researcher.

Do not assume that an advertised model is usable or that a paid plan resolves a proxy problem. If native automatic selection fails, check the token owner's [Copilot plan/license](https://docs.github.com/en/copilot/how-tos/manage-your-account/viewing-and-changing-your-copilot-plan), quotas and applicable policies. Use redacted run URLs and request/error identifiers when contacting GitHub Support, never token values.

## Source coverage

The collector uses these primary RSS/Atom feeds:

- [GitHub changelog](https://github.blog/changelog/feed/) (the publisher may redirect to its general changelog; Copilot filters for AI relevance).
- [OpenAI news](https://openai.com/news/rss.xml).
- [Hugging Face blog](https://huggingface.co/blog/feed.xml).
- [Google AI blog](https://blog.google/technology/ai/rss/).
- [GitHub Agentic Workflows releases](https://github.com/github/gh-aw/releases.atom).

It looks back seven days, selects at most two uncovered announcements per feed, and fetches their article text. HTTPS retrieval and redirects are constrained to the configured publisher domains, responses to 1 MB, article context to 6,000 characters and the full prompt to 110 KB. These are bounded excerpts, not comprehensive research; claims beyond the supplied evidence must not be invented.

Publication dates come from the feed, while verification dates use today's UTC date. Recently merged briefings suppress repeated URLs. Feed/article failures are explicit warnings and recorded coverage gaps; no usable evidence with failed sources stops the run.

Retrieved article text stays in the ephemeral research prompt and is not uploaded as an artifact or committed. Artifacts contain source URL/date metadata and the proposed original Markdown content, with seven-day retention.

Coverage is intentionally incomplete. Add publishers only by updating both the source list and HTTPS allowlist in [the collector](../scripts/daily_ai_trends.py), then test redirects and dates. Do not promise all current AI news.

## Checks on bot-created PRs

GitHub generally does not trigger other workflows from events created with `GITHUB_TOKEN`. Therefore the bot PR may not automatically run **Content checks**, though the trusted publication job already runs the content validator before opening it.

Manually dispatch [Content checks](../.github/workflows/content-checks.yml) on the PR head branch and inspect the result. A manual run is review evidence, not necessarily a substitute for a required PR check. If automatic PR CI is required, use an approved repository-scoped GitHub App or separate fine-grained publication PAT with **Contents: Read and write** and **Pull requests: Read and write**, replacing only the publish job's token. Keep inference and publication credentials separate.

## Maintenance and troubleshooting

No gh-aw compilation or generated lock is needed for the native workflow. Validate YAML with `actionlint`, and run:

```powershell
python scripts\check_content.py
python -m unittest discover -s tests
```

The standard-library tests cover feed dates, proposal validation, allowed paths and Markdown/index rendering. The content validator checks local file targets, topic indexes, verified-note metadata and briefing paths. Neither test suite establishes external availability or factual truth.

Inspect **Actions > Daily AI trends** for the first failed step:

- **Collection:** source access, redirects, dates, evidence or prompt budget.
- **Generation:** token access, native model selection, inference limits or service errors.
- **Validation:** JSON shape, evidence matching, topic paths, metadata or content checks.
- **Publication:** Actions PR-creation permission, branch rules or GitHub API access.

Inspect open PRs before retrying an uncertain publication outcome. Rotate expiring inference credentials, verify sources and do not expose private logs. Disable the workflow in Actions to pause it. GitHub can disable scheduled workflows in public repositories after 60 days without activity; monitor and re-enable as needed.
