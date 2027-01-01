# Daily Copilot research

## Design

[The workflow source](../.github/workflows/daily-ai-trends.md) uses GitHub Copilot through [GitHub Agentic Workflows](https://github.github.com/gh-aw/), currently in public preview. Its committed, compiler-generated `.lock.yml` is the workflow GitHub Actions actually runs. Do not edit the lock file by hand.

It runs daily at **06:17 UTC** (11:47 IST), with a manual dispatch option, a 30-minute timeout and a 60-turn agent limit. Scheduled Actions can be delayed; this is not a guaranteed delivery time. The researcher looks back seven days and compares existing briefings. It skips a run while another `[AI trends]` PR is open, keeping a human review backlog from accumulating.

The Copilot engine explicitly selects `claude-sonnet-5.5`, which the configured token's model discovery advertised with chat-completion support on 2027-01-01. Automatic cost-based routing failed with `no_route` despite successful model discovery, so this workflow does not depend on that routing catalog. An initial `gpt-5.6-luna` pin resolved correctly but repeatedly failed upstream with HTTP 502. If the pinned model becomes unavailable, check the failed run's model-discovery and inference diagnostics and choose a model actually advertised for the token; discovery alone does not prove successful inference.

The agent has read-only GitHub permissions, curated outbound access and workspace editing tools. A separate safe-output job can create at most one PR, limited to 15 changed files and a 100 KB patch. Protected files are blocked. No merge output is enabled. The editorial instructions restrict updates to the root index, technology notes and briefings.

These guardrails do not prove factual correctness or eliminate prompt injection. Review every patch and its sources before merging. Configure a branch ruleset requiring a PR and human approval; do not enable auto-merge for the researcher.

## Publish and activate

The repository is published at [anandtyagaraj/ai-buddy](https://github.com/anandtyagaraj/ai-buddy). Use these steps when activating it or setting up your own fork. Secrets and Actions permissions are repository settings; publishing the workflow files alone does not configure them.

1. Create your intended GitHub repository and publish these files, including the workflow Markdown and compiled lock. Confirm you own or have permission to publish all content. The MIT license covers original contributions, not linked third-party material.
2. Enable GitHub Actions. Under **Settings > Actions > General > Workflow permissions**, enable **Allow GitHub Actions to create and approve pull requests** if your organization permits it. The workflow never requests PR approval; this setting is required for PR creation with the built-in token. Keep the default token read-only; generated safe-output jobs declare their own write permissions.
3. For a **personal repository**, add an Actions secret named `COPILOT_GITHUB_TOKEN`. Use a fine-grained PAT owned by your user account, with **Account permissions > Copilot Requests: Read** and an active Copilot entitlement. Do not use the token from `gh auth token`, an OAuth token or a broad classic PAT. Enter the value in GitHub's secret UI, never in source or a command saved in shell history.
4. Review Copilot inference billing, account/model availability, Actions usage and organizational policies. Running a public repository does not make Copilot inference free. Repository context is processed by Copilot; only enable this on content you are authorized to send to that service.
5. Merge the workflow into the default branch. Open **Actions > Daily AI trends > Run workflow**, select the default branch and run once. Verify authentication, primary-source retrieval, the validator and safe-output publication. A useful result is a source-backed PR; a legitimate quiet day is a documented noop. An inaccessible-source or missing-credential failure is not a quiet day.
6. Review and merge the PR yourself. The first merged briefing will appear in [the briefing index](../briefings/README.md). Require [Content checks](../.github/workflows/content-checks.yml) for ordinary contributor PRs.

For an organization-owned repository with approved centralized Copilot billing, current gh-aw also supports `copilot-requests: write` in the source permissions block instead of the inference PAT. Check [authentication requirements](https://github.github.com/gh-aw/reference/auth/) for your organization, then recompile; do not add this permission to a personal repository.

No reviewer username is hard-coded because the future repository owner is not yet specified. GitHub notifications and an optional repository-specific CODEOWNERS file can route review after publishing.

## Checks on bot-created PRs

GitHub generally does not trigger other workflows from events created with `GITHUB_TOKEN`. Therefore a successfully created research PR may not automatically run **Content checks**, even though the research agent is instructed to run the validator itself.

For the simplest setup, manually dispatch **Content checks** on the PR's head branch and inspect the result before merge. A manually dispatched run is review evidence, not necessarily a substitute for a required PR check in your branch ruleset.

If you require automatic PR CI, configure an approved GitHub App or a separate fine-grained repository PAT for safe-output publication. The PAT needs only this repository, **Contents: Read and write** and **Pull requests: Read and write**. Store it as `AI_TRENDS_PR_TOKEN`, add `github-token: ${{ secrets.AI_TRENDS_PR_TOKEN }}` under `safe-outputs.create-pull-request`, and recompile. Keep inference and PR-publication credentials separate. Never grant workflow write permission to the research bot.

See [triggering CI](https://github.github.com/gh-aw/reference/triggering-ci/) and use the least-privileged option supported by your organization.

## Source coverage and editorial policy

Copilot has no native web-search tool in this setup. The workflow uses `web-fetch` to browse a curated discovery list: GitHub Copilot changelog, OpenAI and Anthropic news, Hugging Face blog, Google AI news, Gemini API changelog, MCP specification and gh-aw releases. Follow-up requests are constrained to the configured domains.

Coverage is intentionally incomplete. Do not promise "all the latest AI news." A source may move, reject automated retrieval or lack reliable dates. The agent must disclose coverage gaps and report blocked research explicitly, rather than inventing news. Expand the discovery list and the network allowlist together when adding a trusted primary publisher.

New notes must be original and source-backed. Publication and verification dates are separate. Each briefing has at most five developments, practical implications, limitations and links to durable notes. No PR is created solely to update a timestamp.

## Maintain the workflow

This workflow was compiled with **gh-aw v1.4.8**. Use the same version for reproducible edits, or upgrade deliberately and review changed generated actions, permissions and credentials.

```powershell
gh extension install github/gh-aw --pin v1.4.8
gh aw version
gh aw compile daily-ai-trends --no-check-update
python scripts/check_content.py
python -m unittest discover -s tests
```

If the extension is already installed, check `gh aw version` before compiling. Commit both the Markdown source and regenerated `.lock.yml`, plus any compiler-generated runtime files under `.github/aw`. `.gitattributes` marks lock files as generated.

The standard-library content validator checks local file targets, root/category indexes, metadata on explicitly verified notes and briefing paths/index membership. It does **not** validate external HTTP availability, Markdown fragment anchors or factual accuracy. There are no package dependencies to install.

Review failed runs in Actions or use `gh aw logs daily-ai-trends` and `gh aw audit RUN_URL`. Never paste tokens or unredacted private logs into issues. Rotate expired credentials, check account quotas and verify source access before retrying. If a PR publication outcome is uncertain, inspect open PRs first to avoid duplicates.

### Model discovery succeeds but inference fails

The 2027-01-01 activation checks accepted the configured secret and model discovery completed, but live inference failed with `502 model_fallback_exhausted` on both tested pins. The latest run's `sandbox/firewall/awf-reflect.json` marked 40 advertised models `model_picker_disabled` and the remaining two `no_agent_endpoint`. No research PR was produced.

This is not evidence that the secret is missing, nor does discovering a model prove that the account can use it. It also does not conclusively establish a license problem: [upstream issue #95089](https://github.com/github/gh-aw/issues/95089) reports the same `502 model_fallback_exhausted` signature on Copilot Free while the same token succeeds through the native CLI. The issue is open; a fix or paid-plan workaround has not been verified here.

Use the manually dispatched [Copilot access check](../.github/workflows/copilot-access-check.yml) to distinguish native inference from the gh-aw proxy path. It uses pinned Copilot CLI 1.0.129 in an empty temporary directory, with all tools denied, built-in MCPs disabled and no repository checkout. It tests one fixed response with the same secret and native `auto` selection; it cannot create, approve or merge PRs. It may consume a Copilot request. An initial native test explicitly rejected `claude-sonnet-5.5` as unavailable, despite the proxy advertising it, so the diagnostic must not assume that proxy discovery establishes native availability.

If native inference succeeds but research fails, investigate the gh-aw/API-proxy path rather than repeatedly rotating tokens or guessing models. If both fail, check the token owner's [Copilot plan and license](https://docs.github.com/en/copilot/how-tos/manage-your-account/viewing-and-changing-your-copilot-plan), model access, quotas and organization policies. Make sure the token belongs to the licensed account. Share run URLs and redacted error/request identifiers with GitHub Support when necessary; never share the token. A successful research run and reviewed PR/noop are still required before considering activation complete.

Disable **Daily AI trends** in Actions to pause research. GitHub can disable scheduled workflows in public repositories after 60 days without repository activity; monitor inactivity and re-enable as needed.
