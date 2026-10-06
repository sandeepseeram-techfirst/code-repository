## AI Observability & Evaluation

AI Observability tracks what an LLM or agent actually did during a run (traces, spans, tokens, latency, errors), while evaluation measures whether that output or trajectory was good and whether a new version improved it. 

In production, they work as a tight loop: traces surface real failures, those failures feed test datasets, and evaluations gate releases before users hit the same bug again.

**Observability** is about understanding what’s happening inside your AI agent by looking at external signals like logs, metrics, and traces. For AI agents, this means tracking actions, tool usage, model calls, and responses to debug and improve agent performance.

## Observability vs. Evaluation 

| Dimension | Observability | Evaluation |
|---|---|---|
| **Core question** | What happened on this run? | Was the result good, and is this version better? |
| **Main artifacts** | Traces, spans, metrics, logs | Scores, pass rates, regression reports |
| **Typical catches** | Timeouts, loops, cost spikes, tool errors | Wrong answers, bad tool picks, regressions |
| **Primary cadence** | Continuous on live traffic | Offline in CI/pre-release; sampled online |


### Core Building Blocks

• **Tracing & spans:** Group an entire task into a trace and break each step—prompt assembly, retrieval, model call, tool invocation—into spans (and multi-turn chats into threads).
• **Operational telemetry:** Latency (median/P99), token counts, spend, retries, timeouts, and infrastructure health—keep these separate from quality scores so a slow run isn't confused with a wrong answer. 

• **Evaluation layers**:
	• Offline evals: Run curated datasets in CI/CD before shipping to catch regressions and compare versions.
	• Online evals: Score live production traffic (often sampled or gated to high-risk traces to control cost) and flag drift.
	• Scorers: Deterministic code checks, RAG/groundedness metrics (context relevance, faithfulness), LLM-as-a-judge for semantic grading, and human annotations.
	• Agent-specific checks: Tool-call accuracy, trajectory/state validation, and full-thread grading when individual turns look fine but the conversation loses state.


### Common Tooling Stack

• Instrumentation & gateways: OpenTelemetry SDKs, OpenLLMetry, OpenLIT, and AI gateways (for routing, budgets, and failover).
• LLM-native & eval platforms: Langfuse, LangSmith, Arize (AX/Phoenix), Pydantic Logfire, Braintrust, and Confident AI.
• Enterprise APM & metrics: Datadog, Dynatrace, New Relic, and Prometheus/Grafana stacks when your org already standardizes there.