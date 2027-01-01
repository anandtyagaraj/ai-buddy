# Graph-grounded codebase reasoning

**Category:** Techniques
Last verified: 2027-01-01

## Short summary

Graph-grounded codebase reasoning gives an AI assistant explicit relationships between code entities so it can investigate dependencies and explain change impact with traceable evidence.

## What it is

Represent files, symbols, modules or services as nodes and relationships such as imports, calls or ownership as typed edges. Attach repository revision and source locations so a traversal can be checked against actual code. A graph may be stored in ordinary structured files or a graph database; a particular product is not required.

The graph narrows a question such as "what depends on this interface?" to a relevant subgraph. The assistant must still read the cited code and validate its answer. Relationships derived from a parser should be distinguished from heuristic or model-inferred connections.

## Why it matters

- **Developers:** explicit dependencies can help locate relevant tests and call sites before changing a shared API.
- **Architects and teams:** traversals can help investigate coupling and ownership across boundaries, provided the graph includes the relevant repositories and runtime integrations.

## Small experiment

*Illustrative scenario, not a reported case study.*

Index one service's imports and symbols at a fixed revision. Select a shared interface and compare graph-assisted impact analysis with ordinary code search on three historical changes. Measure missed dependencies, investigation time and incorrect relationships. Stop if extraction or freshness errors make the graph less reliable than the baseline.

## Important limits

Static extraction can miss reflection, dynamic dispatch, generated code and runtime configuration. A stale graph can point to removed code. A graph edge does not prove causation or that a change is safe; confirm dependencies with source inspection and tests. Model-inferred edges are hypotheses, not facts.

## How it fits

See the [Techniques guide](README.md) for an architecture diagram and an example of how this category connects to a software delivery workflow.

## References

- [Graph database concepts](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/) - primary documentation for nodes, directed relationships, types and properties. The codebase workflow and experiment above are independent conceptual guidance, not a Neo4j performance claim.
- [Original catalog discovery reference](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf#page=14) - historical topic provenance only; not used to verify the explanation above.
