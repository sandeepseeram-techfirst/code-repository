## AI Observability & Evaluation

AI Observability tracks what an LLM or agent actually did during a run (traces, spans, tokens, latency, errors), while evaluation measures whether that output or trajectory was good and whether a new version improved it. 

In production, they work as a tight loop: traces surface real failures, those failures feed test datasets, and evaluations gate releases before users hit the same bug again.

## Observability vs. Evaluation

| Dimension | Observability | Evaluation |
|---|---|---|
| **Core question** | What happened on this run? | Was the result good, and is this version better? |
| **Main artifacts** | Traces, spans, metrics, logs | Scores, pass rates, regression reports |
| **Typical catches** | Timeouts, loops, cost spikes, tool errors | Wrong answers, bad tool picks, regressions |
| **Primary cadence** | Continuous on live traffic | Offline in CI/pre-release; sampled online |

