# SolidJS

**Category:** Languages and frameworks

## Short summary

SolidJS builds interactive web interfaces by tracking which parts depend on changing data.

## What it does and why it helps

Components describe the interface. Reactive signals hold values, and dependent computations or UI updates respond when those values change. This provides a way to express interactions without manually coordinating each affected element.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

In a shopping cart, store quantities as reactive values and derive the total from them. Changing a quantity updates the affected display. Add explicit loading and error handling when prices come from a service.

## How the pieces connect

```mermaid
flowchart LR
    N0["User action"] --> N1["Signal changes"]
    N1["Signal changes"] --> N2["Dependent computation"]
    N2["Dependent computation"] --> N3["Updated interface"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Understand the reactive dependency model before porting patterns from another UI library. Routing and server integration depend on the wider application setup.

## References

- [Project documentation](https://docs.solidjs.com/) - definitions and capabilities.
- [Source discussion, page 54](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=54) - the entry for this topic.
