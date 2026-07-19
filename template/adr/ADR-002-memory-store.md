# ADR-002: Memory Store

| Field | Value |
|-------|-------|
| Status | proposed |
| Date | TODO(AGENT) |
| Deciders | TODO(AGENT) |

## Context

Do we need durable cross-session memory beyond checkpoints and retrieval?

## Decision

TODO(AGENT): `none` | `session_only` | `episodic` | `semantic` | `hybrid`

**Default recommendation:** `session_only` until justified.

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| None / session only | Lowest poison/PII risk | No cross-session personalization |
| Vector episodic | Useful past tasks | Poisoning, stale, cost |
| Semantic store / graph | Structured facts | Conflict/freshness complexity |
| Hybrid | Flexible | Highest ops burden |

## Consequences

If not `none` / `session_only`, must complete `contracts/memory.md` lifecycle rules,
tenant isolation tests, and adversarial memory-poison cases.

## References

- `contracts/memory.md`
- `edge-cases/context-and-memory.md`
