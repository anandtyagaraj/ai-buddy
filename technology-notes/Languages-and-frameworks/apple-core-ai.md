# Apple Core AI

**Category:** Languages and frameworks

## Short summary

Apple Core AI is described in the source as a framework for running models on Apple devices.

## What it does and why it helps

The source describes native Swift integration and local inference, with evaluation support in the Apple development ecosystem. Treat this page as a summary of that source; exact APIs and device requirements need confirmation in current Apple documentation.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Illustrative design: a mobile app processes text locally, presents the result and records evaluation outcomes during development.

## How the pieces connect

```mermaid
flowchart LR
    N0["App input"] --> N1["Local model execution"]
    N1["Local model execution"] --> N2["Result"]
    N2["Result"] --> N3["User interface"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

This entry has only been corroborated against the supplied PDF. Do not assume its product naming or API availability is verified independently.

## References

- [Source discussion, page 53](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=53) - the entry for this topic.
