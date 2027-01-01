# CALM

**Category:** Languages and frameworks

## Short summary

CALM represents software architecture as structured data that tools can read.

## What it does and why it helps

The Common Architecture Language Model describes systems and connections in a standardized format. Keeping that model in version control lets teams review architecture changes and use tooling to validate structure or produce views. A diagram becomes one view of the model.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Describe a browser, an API and a database, including their connections. When a proposed change adds a new external service, review the model change and run the relevant architecture checks in the delivery pipeline.

## How the pieces connect

```mermaid
flowchart LR
    N0["Architecture model"] --> N1["Version control"]
    N1["Version control"] --> N2["Validation and views"]
    N2["Validation and views"] --> N3["Design review"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

The model must be maintained. A correct diagram or schema does not prove the deployed infrastructure matches the design.

## References

- [Project documentation](https://calm.finos.org/) - definitions and capabilities.
- [Source discussion, page 53](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=53) - the entry for this topic.
