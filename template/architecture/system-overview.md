# System Overview

Canonical production architecture (framework-neutral).

```
                    ┌─────────────────┐
                    │  API Gateway /  │
                    │  AuthN / AuthZ  │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Conversation /  │
                    │ Session Manager │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Context Builder │◄── retrieval, memory (optional), policies
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Planner /       │  code-owned workflow graph
                    │ Orchestrator    │  + optional agent nodes
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Tool            │◄── policy check, sandbox, idempotency
                    │ Orchestrator    │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Tool Layer      │  APIs, MCP, DB, browser, code exec
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Verifier /      │  schemas, tests, graders, HITL
                    │ Guardrails      │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Response + Audit│
                    └─────────────────┘

Supporting: State store · Secrets · Vector/graph store · Logs/metrics/traces · Queues
```

## Components (responsibilities)

| Component | Owns | Must not own |
|-----------|------|--------------|
| API Gateway | AuthN, rate limits, request validation | Business planning |
| Session Manager | Thread ids, history bounds | Tool authZ |
| Context Builder | Retrieve/filter/rank/compress/assemble | Side effects |
| Orchestrator | Control flow, budgets, checkpoints | Downstream ACL decisions |
| Model Gateway | Routing, timeouts, fallbacks | Product policy |
| Tool Orchestrator | Validation, policy, retries, approvals | Prompt wording |
| Tools | Deterministic I/O | Trusting model auth claims |
| Verifier | Ground-truth checks | Silent mutation of user intent |
| State store | Durable progress, approvals | Unbounded raw history forever |

## Control-flow rule

**Code owns invariants and authZ. The model proposes; the system disposes.**

## Minimum viable slice

For first implementation, collapse to:

1. Gateway + session
2. One orchestrated loop with budgets
3. 1–3 tools with schemas
4. Schema verifier
5. Traces + one golden eval

Expand only when evals demand it.
