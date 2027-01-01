# Kagent

**Category:** Languages and frameworks

## Short summary

Kagent lets teams deploy and operate AI agents using Kubernetes.

## What it does and why it helps

It brings agent definitions and their runtime into the Kubernetes operating model. Platform teams can manage agents alongside other workloads instead of inventing separate deployment procedures for every assistant. Model and tool integrations provide the capabilities an agent needs.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

An operations assistant could query approved diagnostic tools while Kubernetes manages its execution. Define the agent and its allowed tools, deploy through the existing delivery process and observe its behavior before extending permissions.

## How the pieces connect

```mermaid
flowchart LR
    N0["Agent definition"] --> N1["Kubernetes deployment"]
    N1["Kubernetes deployment"] --> N2["Agent runtime"]
    N2["Agent runtime"] --> N3["Approved tools"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

This adds the most value to teams already able to operate Kubernetes. Installing it does not remove the need to control what agents can access.

## References

- [Project documentation](https://kagent.dev/) - definitions and capabilities.
- [Source discussion, page 51](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=51) - the entry for this topic.
