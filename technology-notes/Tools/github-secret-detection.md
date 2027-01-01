# GitHub Secret Detection

**Category:** Tools

Last verified: 2027-01-01

## Short summary

GitHub secret scanning can detect recognized credential formats in repositories and, with push protection enabled, block selected secrets before they enter the repository.

## What it is

Secret scanning searches repository contents for credential patterns associated with supported providers. GitHub has added detectors for Anthropic OAuth access tokens, client secrets, refresh tokens, Baseten API keys, LogicMonitor SCIM tokens, and Stone Pagamentos Transactional PRD API keys.

Push protection may block commits when the recognized secret type is included in its default set. The supplied announcement says push protection now blocks Anthropic OAuth access tokens and client secrets by default when enabled.

GitHub also operates a secret-scanning partnership flow. For a detected Baseten key in a public repository, the announcement says GitHub reports the key to Baseten through the partnership program so it can be revoked or rotated.

## Why it matters

**Developers:** Recognized credential types can appear in alerts or push-protection failures, giving teams an opportunity to remove and rotate secrets before or after code reaches a repository.

**Architects and teams:** Secret detection is a control that should sit alongside repository policy, secret-storage conventions, incident response, and auditability. Teams need to define who responds to alerts, how quickly keys are revoked or rotated, and how exceptions are recorded.

Push protection changes developer workflow only for secret types configured and repositories where the feature is available and enabled. It does not replace runtime secret management or eliminate credentials already committed in history.

## Small experiment

This is an illustrative experiment: create a throwaway private repository and a deliberately invalid test token that matches a non-sensitive supported credential format in a local test file.

Establish a baseline with push protection disabled and confirm only the normal repository checks run. Enable push protection according to the repository's available settings, add the test value through a branch or commit, and record whether the push is blocked and whether an alert is produced.

Stop after one test per detector type, or after 30 minutes, and remove the test repository and values. Do not use real credentials or treat a test that uses an obviously invalid value as proof of detector accuracy.

## Important limits

- The supplied announcement does not report false-positive or false-negative rates.
- Push-protection behavior depends on repository settings and the specific secret type.
- The public-repository and organization-owned private or internal-repository availability differs as described in the announcement.
- Partner notification and revocation are issuer-specific processes, not guaranteed recovery or prevention for every secret.
- Secret scanning cannot prove that a credential is absent or that a repository is free of all sensitive information.

## References

- [Secret scanning adds Anthropic and Baseten detectors](https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/)
