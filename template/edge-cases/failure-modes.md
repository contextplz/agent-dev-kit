# Failure Modes

| Problem | Why | Mitigation |
|---------|-----|------------|
| Hallucination | Weak grounding | Retrieval + verification + schemas |
| Wrong tool | Ambiguous ACI | Better descriptions; fewer overlaps; enums |
| Infinite loop | No caps / stuck policy | max_iterations; repeat detection; escalate |
| Context overflow / rot | Unbounded history/tools | Compaction; JIT retrieval; clear tool payloads |
| Stale memory | No freshness | Timestamps; revalidate; TTL |
| API / provider failure | Dependency outage | Retry; fallback model; degrade gracefully |
| Prompt injection | Untrusted content | Containment; PEP; split reader/actor |
| Double side effect | At-least-once retry | Idempotency keys; upsert |
| Lost HITL | Pause without durable state | Checkpoints + approval records |
| Handoff context loss | Specialist missing facts | Structured handoff; shared session subset |
| Silent quality drift | Unpinned changes | Version pins + regression evals |
| Cost runaway | Loops / fat context | Budgets; alerts; cheaper routes |
| AuthZ bypass attempt | Model “decides” access | Complete mediation in code |
| Schema rug-pull | MCP tool drift | Hash pin; alert; deny until review |
| Partial failure | Mid-graph crash | Checkpoints; compensation |
| Poison-pill task | Irrecoverable bad input | Fast fail; quarantine; do not infinite repair |

Expand project-specific rows below:

| Problem | Mitigation | Owner |
|---------|------------|-------|
| TODO(AGENT) | | |
