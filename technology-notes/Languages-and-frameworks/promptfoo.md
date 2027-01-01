# Promptfoo

**Category:** Languages and frameworks

## Short summary

Promptfoo runs repeatable evaluations of prompts and AI applications.

## What it does and why it helps

You define inputs, providers or application endpoints, and assertions about acceptable responses. It runs the cases and shows which configurations pass or fail. The same suite can be rerun after changing a prompt, model or retrieval setup.

## Example: putting it to work

*Illustrative scenario, not a reported case study.*

For a support assistant, create cases covering ordinary questions, missing information and requests outside its scope. Compare two prompt versions and block a release when an important case regresses. Keep a human-reviewed subset to assess the quality of automated graders.

## How the pieces connect

```mermaid
flowchart LR
    N0["Test cases"] --> N1["Application or model"]
    N1["Application or model"] --> N2["Assertions and graders"]
    N2["Assertions and graders"] --> N3["Comparison report"]
```

This is a conceptual flow, not a complete deployment design.

## Important limits

Passing a finite suite does not establish that every possible conversation is safe or correct. Model-based grading can also vary.

## References

- [Project documentation](https://www.promptfoo.dev/docs/intro/) - definitions and capabilities.
- [Source discussion, page 52](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=52) - the entry for this topic.
