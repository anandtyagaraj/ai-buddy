# Presidio

**Category:** Languages and frameworks

## Short summary

Presidio finds sensitive information in data and can replace or remove it.

## What it does and why it helps

Its analyzer recognizes entities using language models, patterns and custom rules. Its anonymization components then transform the detected spans. This separates deciding which text is sensitive from deciding how that text should be handled.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

Before a support ticket is sent to a text-processing service, detect customer names and contact details and replace them with placeholders. Evaluate the recognizers on representative tickets and add rules for organization-specific identifiers.

## How the pieces connect

```mermaid
flowchart LR
    N0["Original text"] --> N1["Entity detection"]
    N1["Entity detection"] --> N2["Redaction rules"]
    N2["Redaction rules"] --> N3["Transformed text"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Detection is imperfect. Measure missed entities and incorrect matches; redacting a name alone does not guarantee that the remaining text cannot identify someone.

## References

- [Project documentation](https://presidio.dataprivacystack.org/) - definitions and capabilities.
- [Source discussion, page 52](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=52) - the entry for this topic.
