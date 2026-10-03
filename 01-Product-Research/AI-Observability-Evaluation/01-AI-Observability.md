## AI Observability & Evaluation

AI Observability tracks what an LLM or agent actually did during a run (traces, spans, tokens, latency, errors), while evaluation measures whether that output or trajectory was good and whether a new version improved it. 

In production, they work as a tight loop: traces surface real failures, those failures feed test datasets, and evaluations gate releases before users hit the same bug again.

