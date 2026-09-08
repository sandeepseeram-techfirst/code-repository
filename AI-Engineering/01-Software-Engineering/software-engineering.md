## Software Engineering 

Production AI work is mostly software engineering: reliable APIs, data handling, testing, observability, and deployment—not just model calls.

| Area                | Practical target                                                                 | Why it matters in AI systems                                |
| ------------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Python fundamentals | Types, functions, classes, errors, modules, virtual environments, pyproject.toml | Clean, maintainable services and reproducible environments  |
| Async & concurrency | asyncio, threads/processes, connection pools, timeouts                           | LLM calls, retrieval, and external APIs are I/O-heavy       |
| Data handling       | pydantic, dataclasses, JSON, CSV/Parquet, generators, typing                     | Validate requests, schemas, and pipeline payloads           |
| APIs                | FastAPI, HTTP semantics, retries, streaming responses                            | Expose models/agents safely and predictably                 |
| Persistence         | PostgreSQL basics, Redis, object storage concepts, migrations                    | Conversation state, feature stores, artifacts, caches       |
| Testing             | pytest, fixtures, mocks, contract tests, load tests                              | Prevent regressions in retrieval, tools, and integrations   |
| Packaging & ops     | Docker, structured logging, tracing, metrics, secrets, CI/CD                     | Ship AI services with SRE-grade reliability                 |
| AI libraries        | openai/provider SDKs, Hugging Face, PyTorch, LangChain/LangGraph as needed       | Integrate models without coupling the product to one vendor |

