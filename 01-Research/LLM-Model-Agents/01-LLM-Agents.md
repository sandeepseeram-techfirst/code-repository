## Large Language Model Agents

Large language models (LLMs) have revolutionized a wide range of domains. In particular, LLMs have been developed as agents to interact with the world and handle various tasks.

* Foundation of LLMs
* Reasoning
* Planning, tool use
* LLM agent infrastructure
* Retrieval-augmented generation
* Code generation, data science
* Multimodal agents, robotics
* Evaluation and benchmarking on agent applications
* Privacy, safety and ethics
* Human-agent interaction, personalization, alignment
* Multi-agent collaboration

### Main techniques covered

**Chain-of-Thought (CoT):** Ask the model to write intermediate steps—such as equations, intermediate facts, or a plan—before the final answer. This makes complex arithmetic, logic, and planning tasks more tractable.

**Self-consistency:** Generate multiple independent reasoning paths, then select the answer supported most often. This reduces the impact of a single flawed chain of thought.

**Tree/structured search:** Explore several candidate reasoning branches, evaluate them, and retain or expand the most promising ones—similar in spirit to search algorithms used in planning and problem solving.

**Decomposition:** Break a difficult problem into smaller, verifiable subproblems; solve each piece, then combine the results.

**Verification and reflection:** Use the model to check its own intermediate work, identify inconsistencies, and revise the reasoning before finalizing an answer.


### Practical takeaway
For an engineering use case—such as an agent triaging an incident or generating a data-pipeline fix—the useful pattern is: state the goal, decompose it, reason over evidence/tool outputs, verify assumptions, then act or answer. The lecture’s key lesson is that more “thinking tokens” and better-structured intermediate reasoning can materially improve task performance, but they do not eliminate hallucination, incorrect premises, or the need for external validation.


LLMs augmented with reasoning, planning, memory, retrieval, tools, and feedback loops so they can act in an environment—not merely generate text. Its core argument is that real-world work requires decomposition, external knowledge/tools, iteration, and often multiple specialized agents.

| Capability                | What it adds                                   | Production example                                                                                           |
| ------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Reasoning and planning    | Breaks a goal into ordered steps               | An SRE incident agent creates a triage plan: check alerts, correlate logs, identify change, propose rollback |
| Tool use                  | Lets the model execute real actions            | Calls APIs, runs SQL, queries Kubernetes, opens tickets, executes Terraform plan                             |
| Retrieval                 | Grounds responses in current/private knowledge | Retrieves runbooks, architecture diagrams, policy documents, and past incident reports                       |
| Memory                    | Preserves task state across steps              | Remembers prior failed remediation attempts and current incident timeline                                    |
| Feedback                  | Enables verification and correction            | Validates whether a deployment succeeded, tests a fix, or checks policy compliance                           |
| Multi-agent collaboration | Divides complex work among specialists         | Planner, code reviewer, security reviewer, and deployment agent cooperate                                    |