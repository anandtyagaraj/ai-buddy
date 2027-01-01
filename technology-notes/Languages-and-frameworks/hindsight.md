# Hindsight

**Category:** Languages and frameworks

## Short summary

Hindsight gives an AI agent memory that can be used across conversations.

## What it does and why it helps

It offers operations to retain information, recall relevant memories and reflect on accumulated information. The application uses retrieved memories as context for a later interaction instead of sending every past conversation to the model. Separate memory banks help organize whose information is being stored.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

A project assistant could remember agreed terminology and prior decisions, then retrieve relevant decisions when a user resumes work next week. Establish what may be stored and how updates or deletions should be handled.

## How the pieces connect

```mermaid
flowchart LR
    N0["Conversation"] --> N1["Retain memory"]
    N1["Retain memory"] --> N2["Recall relevant facts"]
    N2["Recall relevant facts"] --> N3["Next agent response"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Stored observations may be incorrect or outdated. Evaluate recall quality and prevent one user from accessing another user's memory.

## References

- [Project documentation](https://hindsight.ai/oss/) - definitions and capabilities.
- [Source discussion, page 53](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=53) - the entry for this topic.
