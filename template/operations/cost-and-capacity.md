# Cost and Capacity

## Cost drivers

- Model tokens (input dominated by context/tools)
- Tool calls (especially browser/code/search)
- Retries and evaluator loops
- Long HITL waits holding resources (should not)

## Controls

- Context budgets + compaction
- Deferred tool loading
- Token-efficient tool results
- Model routing (cheap for triage)
- Cache idempotent reads
- Cap fan-out and iterations
- Per-tenant quotas

## Capacity planning (fill)

| Resource | Peak | Headroom | Scale trigger |
|----------|------|----------|---------------|
| Agent workers | TODO(AGENT) | | |
| Tool sandboxes | | | |
| Queue depth | | | |
| DB / state store | | | |

## Unit economics

Track **cost per successful task** and **cost per safety incident avoided** (qualitative).
Alert on daily burn anomalies.
