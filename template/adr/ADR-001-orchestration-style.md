# ADR-001: Orchestration Style

| Field | Value |
|-------|-------|
| Status | proposed |
| Date | TODO(AGENT) |
| Deciders | TODO(AGENT) |

## Context

Choose how control flow is owned: deterministic workflow, open agent loop, or hybrid.

## Decision

TODO(AGENT): `workflow` | `agent` | `hybrid`

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| Deterministic workflow | Predictable cost/latency; easy compliance | Weak on unknown branches |
| Open agent loop | Flexible tool use | Harder to eval; higher agency risk |
| Hybrid graph (recommended default) | Code owns invariants; agent nodes where needed | More upfront design |

## Consequences

- HITL / approval nodes placement: TODO(AGENT)
- Framework/harness choice (optional): TODO(AGENT) — keep inspectable
- Eval strategy must match control-flow complexity

## References

- `architecture/patterns.md`
- `contracts/agent-loop.md`
- Anthropic Building Effective Agents (see SOURCES.md)
