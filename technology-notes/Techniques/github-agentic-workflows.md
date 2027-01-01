# GitHub Agentic Workflows

**Category:** Techniques
Last verified: 2027-01-01

## Short summary

GitHub Agentic Workflows expresses an AI-assisted repository task as Markdown instructions with YAML configuration, then compiles it into a GitHub Actions workflow. It can use GitHub Copilot to research changes and propose pull requests.

## What it is

The `gh aw` GitHub CLI extension compiles a workflow source into a committed `.lock.yml` file. Configuration selects the engine, triggers, tools, network destinations and permitted outputs. The agent can read and edit its workspace, while separate permission-controlled jobs execute declared GitHub writes through safe outputs.

This repository initially tested that pattern, but its API-proxy inference failed for the configured account. The [daily research workflow](../../.github/workflows/daily-ai-trends.yml) now uses the native Copilot CLI with no tools and a separate Markdown-validation/PR-publication job. See [automation setup](../../docs/automation.md) for the observed compatibility limitation; this does not establish that Agentic Workflows fails for every account.

## Why it matters

- **Developers:** recurring documentation and investigation tasks can produce reviewable patches rather than an unstructured chat answer.
- **Architects and teams:** explicit tools, outbound access and output quotas make the automation easier to reason about and audit. Human review remains necessary for factual correctness and adoption decisions.

## Small experiment

*Illustrative scenario, not a reported case study.*

Run a manually triggered documentation updater on a public test repository. Limit it to one PR and a few primary sources. Measure reviewer correction rate, useful updates, runtime and inference usage over a week. Stop if it repeatedly invents claims or requires more review effort than manual research.

## Important limits

GitHub Agentic Workflows is in public preview. Compilation validates configuration, not the truth of generated content. Copilot's `web-fetch` tool retrieves pages; it is not native web search, so a curated source list has coverage gaps. Credentials, Copilot entitlement, repository policies and inference costs must be checked before activation.

## References

- [GitHub Agentic Workflows](https://github.github.com/gh-aw/) - workflow model, public preview and guardrails.
- [Tools reference](https://github.github.com/gh-aw/reference/tools/) - editing, shell tools and Copilot web-fetch limitations.
- [Safe pull request outputs](https://github.github.com/gh-aw/reference/safe-outputs-pull-requests/) - PR creation, quotas and protected files.
- [Copilot engine reference](https://github.github.com/gh-aw/reference/engines/copilot/) - authentication and execution.
