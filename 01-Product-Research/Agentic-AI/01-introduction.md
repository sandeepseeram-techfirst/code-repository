## Agentic AI 

### Agent Substrate

**Agent Substrate** is the open-source runtime that powers every agent deployed through kagent. 
It is a CNCF Sandbox project that runs AI agents on Kubernetes with sandboxing, automatic idle suspension, and fast resume—rather than treating each agent like a long-running microservice.

### How it works? 
Agent Substrate is built around a few core ideas:

1. Actors, not pods. Each conversation or agent session runs as an isolated "actor" in its own sandbox (gVisor or a microVM). Thousands of these actors share a small pool of warm worker pods instead of consuming a full pod each.

