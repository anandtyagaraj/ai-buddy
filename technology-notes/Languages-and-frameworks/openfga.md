# OpenFGA

**Category:** Languages and frameworks

## Short summary

OpenFGA answers whether a particular user may perform an action on a particular resource.

## What it does and why it helps

It stores relationships such as membership and ownership and evaluates them against an authorization model. An application sends a permission question and uses the result to allow or reject the request. This is useful when access depends on individual documents, folders or organizations.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Alice belongs to the finance team, and that team can view a shared folder. Model the relationships so files in that folder inherit access. Before returning a file, the application asks whether Alice can view it.

## How the pieces connect

```mermaid
flowchart LR
    N0["Application request"] --> N1["Permission check"]
    N1["Permission check"] --> N2["Model and relationships"]
    N2["Model and relationships"] --> N3["Allow or deny"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Authentication still establishes who Alice is. Your application must enforce the authorization result and keep relationship records synchronized with business changes.

## References

- [Project documentation](https://openfga.dev/docs/fga) - definitions and capabilities.
- [Source discussion, page 52](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=52) - the entry for this topic.
