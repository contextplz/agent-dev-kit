# Contract: State and Durability

## What to persist

| State | Required when |
|-------|---------------|
| Run / thread id | Always |
| Plan / step cursor | Multi-step workflows |
| Tool call records | Side effects or debugging |
| Approval records | T1/T2 |
| Checkpoints | Crash, HITL wait, long tools |
| Budgets consumed | Always for capped runs |

## Semantics

Assume **at-least-once** execution for tools/activities under retry.

- Orchestrator generates **stable idempotency keys** before side effects
- Sinks upsert/dedupe by key
- Do not replay completed expensive model/tool steps blindly on resume

## Checkpoint policy

Checkpoint after:

- Model decision that selects a side-effecting tool
- Tool completion
- Approval grant/deny
- Control-flow branch

## HITL waits

Pause without burning workers: durable timer/signal; resume with approval id.

## Concurrency

- Deduplicate user retries with stable workflow/run id
- Cap parallel tools; serialize conflicting writes
- Document isolation level for shared state

## Cancellation

User cancel must: stop scheduling new tools, best-effort cancel in-flight where safe,
persist terminal state `cancelled`.
