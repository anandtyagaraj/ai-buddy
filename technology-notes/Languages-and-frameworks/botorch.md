# BoTorch

**Category:** Languages and frameworks

## Short summary

BoTorch helps choose the next experiment when experiments are expensive.

## What it does and why it helps

It uses Bayesian optimization: fit a probabilistic model to previous measurements, then choose a promising new input using an acquisition function. That function balances testing uncertain areas against improving the best result already observed. BoTorch provides customizable building blocks on top of PyTorch.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Suppose testing a new material takes a day. Feed in previous ingredient proportions and measured strength, ask for the next candidate, run the physical experiment and add its result. Repeat until the experimental budget is exhausted.

## How the pieces connect

```mermaid
flowchart LR
    N0["Measured experiments"] --> N1["Probabilistic model"]
    N1["Probabilistic model"] --> N2["Next candidate"]
    N2["Next candidate"] --> N3["New measurement"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

You still define the objective, valid input ranges and constraints. Poor measurements or an unsuitable model can lead to poor experiment choices.

## References

- [Project documentation](https://botorch.org/) - definitions and capabilities.
- [Source discussion, page 51](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=51) - the entry for this topic.
