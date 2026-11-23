## Agentic AI 

### Agent Substrate 

**Agent Substrate** is the open-source runtime that powers every agent deployed through kagent. 
It is a CNCF Sandbox project that runs AI agents on Kubernetes with sandboxing, automatic idle suspension, and fast resume—rather than treating each agent like a long-running microservice. 

### How it works? 
Agent Substrate is built around a few core ideas:

1. Actors, not pods. Each conversation or agent session runs as an isolated "actor" in its own sandbox (gVisor or a microVM). Thousands of these actors share a small pool of warm worker pods instead of consuming a full pod each.

2. Sleep when idle, wake in milliseconds. When an agent is waiting on a human or a model, Agent Substrate snapshots it to storage and frees the worker. The next request routes through the atenet router, and the agent resumes on any warm worker with capacity—reported in as little as 150ms.

3. 10× density. Packing idle agents onto a few warm workers gives roughly 10× higher agent density than standard container runtimes.

4. Zero-trust sandboxing. Every actor and harness gets its own sandbox with no ambient credentials and default-deny egress. A per-agent certificate provides identity, and an egress gateway injects credentials only for policy-allowed calls.

### The kagent split

**kagent** and **Agent Substrate** divide responsibilities cleanly: kagent decides what, Agent Substrate decides where*


| Layer           | Resource      | Responsibility                                                     |
| --------------- | ------------- | ------------------------------------------------------------------ |
| kagent          | AgentTemplate | The model, prompt, MCP tools, skills and plugins                   |
| Agent Substrate | Harness       | The runtime, warm WorkerPool and where snapshots go                |
| Both            | Agent         | Joins one template to one harness; callers reach it via A2A or MCP |

Callers reach an Agent over A2A or MCP, and every chat becomes a sandboxed Session running as an Agent Substrate Actor. 

In short, it is an agent-native scheduler and isolation layer: it treats agents as stateful, mostly-idle, untrusted workloads and optimizes the runtime accordingly.