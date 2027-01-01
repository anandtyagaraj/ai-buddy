# Deep Agents

**Category:** Languages and frameworks

## Short summary

Deep Agents supplies the working machinery around an AI model for longer tasks.

## What it does and why it helps

An agent harness manages more than a prompt: it coordinates planning, tool use, files and delegated subtasks. Deep Agents packages these capabilities for applications using the LangChain ecosystem, letting developers build an agent that can carry work across multiple steps.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

A migration assistant could inspect a project, make a migration plan, delegate inspection of individual modules and save findings before proposing edits. Supply repository tools and checkpoints for changes that require approval.

## How the pieces connect

```mermaid
flowchart LR
    N0["User task"] --> N1["Plan and agent loop"]
    N1["Plan and agent loop"] --> N2["Tools and subagents"]
    N2["Tools and subagents"] --> N3["Files and result"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Tool permissions and evaluation remain application responsibilities. A plan produced by a model can be wrong even when execution succeeds.

## References

- [Project documentation](https://docs.langchain.com/oss/python/deepagents/overview) - definitions and capabilities.
- [Source discussion, page 51](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=51) - the entry for this topic.
