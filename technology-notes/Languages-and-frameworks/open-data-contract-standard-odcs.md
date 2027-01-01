# Open Data Contract Standard (ODCS)

**Category:** Languages and frameworks

## Short summary

ODCS records the promises a data producer makes to the teams consuming its data.

## What it does and why it helps

It describes a dataset in YAML: its fields, data types, quality rules, ownership and service expectations. This creates a reviewable agreement between the team publishing data and the teams building reports or applications from it. A contract file needs validation tools and operational checks to enforce its promises.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

An orders dataset might promise a unique order ID, a nonnegative total and a daily refresh. A proposed schema change can then be reviewed against that agreement before it breaks a finance report. Start with one shared dataset and agree on requirements with its consumers.

## How the pieces connect

```mermaid
flowchart LR
    N0["Producer agreement"] --> N1["YAML contract"]
    N1["YAML contract"] --> N2["Validation checks"]
    N2["Validation checks"] --> N3["Consumer dataset"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

A valid contract document does not prove the actual data meets the contract. Connect it to schema and quality checks.

## References

- [Project documentation](https://bitol-io.github.io/open-data-contract-standard/latest/) - definitions and capabilities.
- [Source discussion, page 51](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=51) - the entry for this topic.
