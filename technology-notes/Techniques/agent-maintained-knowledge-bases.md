# Agent-maintained knowledge bases

**Category:** Techniques
Last verified: 2027-01-01

## Short summary

An agent-maintained knowledge base stores durable, reviewable facts and decisions outside a chat session so later tasks can retrieve relevant context. The useful unit is a sourced record, not an unchecked summary of everything an agent said.

## What it is

Keep records in a versioned store such as repository Markdown, structured files or a database. Each record should identify its source, verification date, owner and scope. Retrieval supplies a small relevant subset to an agent; proposed updates pass validation and review before becoming trusted context.

For example, GitHub Agentic Workflows provides branch-backed repo memory that persists files between runs. That storage capability is not by itself a fact-checking system. This repository deliberately uses reviewed topic notes and merged briefings instead of enabling an additional writable memory branch.

## Why it matters

- **Developers:** build commands, known integration constraints and past debugging findings can be reused without rediscovering them in each session.
- **Architects and teams:** versioned decisions and source ownership make it easier to track why a constraint exists, who can change it and when it needs revalidation.

## Small experiment

*Illustrative scenario, not a reported case study.*

Choose ten recurring support or build questions. Create a small set of human-reviewed notes with evidence and expiry/review criteria. Compare answer correctness and investigation time with and without retrieval. Reject updates that lack sources; stop expanding the system if review cost outweighs the saved work.

## Important limits

Stale or poisoned memory can repeatedly reinforce an error. Separate observations from instructions, never store secrets in public memory, restrict write access and retain history for rollback. Retrieval relevance, freshness and conflict handling need independent checks; persistence alone does not improve reasoning.

## How it fits

See the [Techniques guide](README.md) for an architecture diagram and an example of how this category connects to a software delivery workflow.

## References

- [GitHub Agentic Workflows repo memory](https://github.github.com/gh-aw/reference/repo-memory/) - a concrete implementation of persistent, branch-backed files; capability documentation, not evidence of improved answer quality.
- [Contribution standards](../../CONTRIBUTING.md) - this repository's proposed review and freshness practices.
- [Original catalog discovery reference](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=14) - historical topic provenance only; not used to verify the explanation above.
