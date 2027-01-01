# Agentic Resource Discovery

**Category:** Platforms

Last verified: 2027-01-01

## Short summary

Agentic Resource Discovery is a catalog protocol intended to let agents find tools, skills, and data sources at runtime. Open Knowledge Format records describe variables and how to retrieve live publisher data.

## What it is

Agentic Resource Discovery 1.0 uses AI Catalog entries identified by URNs and exposes discovery through a federated HTTP search interface. Entries may carry JSON-LD vocabularies, provenance, trust manifests, and publisher-specific metadata.

Open Knowledge Format describes a data variable rather than duplicating its contents. A record can include the variable definition, units, caveats, source, and a URL or query template for obtaining live values from the original publisher.

Banyan is a discovery service using these formats. It reports coverage of more than 125,000 public variables and can expose its catalog through MCP. The service is not a database of copied rows; the agent follows the source access template to retrieve current numbers.

## Why it matters

**Developers:** This approach can replace hardcoded data connectors with runtime discovery and reduce repetitive schema exploration. MCP clients can search a catalog, then call the returned publisher access template.

**Architects and teams:** Discovery federation can separate catalog ownership, source attribution, credentials, and policy boundaries. Teams still need data classification, access control, rate-limit handling, source verification, and a fallback when a publisher is unavailable or changes its interface.

A catalog description is not an assurance of correctness or suitability. Applications should verify returned values, units, time periods, and caveats rather than treating discovery as an answer-generation step.

## Small experiment

This is an illustrative experiment: choose one non-sensitive question that requires a known public variable, such as a GDP or population statistic, and compare it with direct source access.

Establish a baseline by recording the time and number of requests required to find the variable and query its publisher manually. Then use Banyan or another compatible catalog to discover the variable and follow its access template.

Compare response accuracy, retrieval steps, source attribution, caveats found, and failures. Stop after 10 questions or after 30 minutes; do not expand the experiment until discovery, source access, and output verification are repeatable.

## Important limits

- The supplied announcement is a publisher description, not an independent interoperability or security assessment.
- The reported catalog size and examples may change or reflect coverage from particular registries.
- Federated provenance and trust metadata do not guarantee that a source is reliable or appropriate for a use case.
- Publisher APIs and schemas can change; access templates need monitoring and bounded retries.
- Private catalogs can require additional authentication and governance that were not demonstrated by the public Banyan example.

## References

- [Agentic Resource Discovery 1.0 and Banyan: Connecting Agents to the World's Open Data](https://huggingface.co/blog/agentic-resource-discovery)
