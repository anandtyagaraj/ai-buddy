# TLA+

**Category:** Languages and frameworks

## Short summary

TLA+ describes system behavior mathematically so design errors can be found before they become implementation bugs.

## What it does and why it helps

A model captures possible states and transitions. Properties express rules the design must obey. Exploring the model can expose unexpected interactions in distributed or concurrent systems that ordinary happy-path examples miss.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Model a reservation service with two clients competing for one remaining seat. Require that successful reservations never exceed capacity. Explore interleavings around reads, writes and retries before selecting the implementation strategy.

## How the pieces connect

```mermaid
flowchart LR
    N0["System specification"] --> N1["Properties"]
    N1["Properties"] --> N2["Model exploration"]
    N2["Model exploration"] --> N3["Design correction"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Results apply to the model and assumptions being checked. Keep the specification aligned with the implementation and retain ordinary software tests.

## References

- [Project documentation](https://lamport.azurewebsites.net/tla/tla.html) - definitions and capabilities.
- [Source discussion, page 55](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=55) - the entry for this topic.
