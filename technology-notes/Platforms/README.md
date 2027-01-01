# Platforms

## What this category covers

Platforms provide shared capabilities that applications and teams build on. They commonly combine a control plane, runtime services, integrations and operational visibility.

## How it fits into a system

```mermaid
flowchart TB
    A[Applications and teams] --> B[Platform API or portal]
    B --> C[Control plane and policies]
    C --> D[Runtime, data or infrastructure]
    D --> E[Telemetry and operations]
    E --> C
```

The diagram shows a common way this category relates to day-to-day engineering. A specific item may cover only one part of the flow. Use its topic page to understand that item's role and limits.

## When it can help

Use a platform when multiple workloads need a capability that would be costly or inconsistent to build and operate separately. Check integration, reliability, security, capacity and ownership needs before moving a real workload.

## Example

A team running multiple model services could evaluate a platform with one low-risk service first. It measures deployment effort, latency, reliability and operational workload before expanding.

## Topics

- [Agent Client Protocol (ACP)](agent-client-protocol-acp.md)
- [Agent Plugins](agent-plugins.md)
- [agentgateway](agentgateway.md)
- [Agentic Resource Discovery](agentic-resource-discovery.md)
- [AWS DevOps Agent](aws-devops-agent.md)
- [Claude Managed Agents](claude-managed-agents.md)
- [Decision models](decision-models.md)
- [Kafka share groups](kafka-share-groups.md)
- [KAITO](kaito.md)
- [KServe](kserve.md)
- [LibreChat](librechat.md)
- [LiteLLM](litellm.md)
- [llm-d](llm-d.md)
- [Microsoft Copilot Retrieval API](microsoft-copilot-retrieval-api.md)
- [Netris](netris.md)
- [Omnigent](omnigent.md)
- [Restate](restate.md)
- [Talos Linux](talos-linux.md)
- [Temporal](temporal.md)
- [VAST DataStore](vast-datastore.md)
- [vCluster](vcluster.md)
- [VictoriaLogs](victorialogs.md)
- [VictoriaMetrics](victoriametrics.md)
