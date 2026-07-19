# ADR-003: Model Routing

| Field | Value |
|-------|-------|
| Status | proposed |
| Date | TODO(AGENT) |
| Deciders | TODO(AGENT) |

## Context

Balance quality, latency, and cost across triage, reasoning, extraction, and judging.

## Decision

Document pins in `contracts/model-gateway.md`. Summary:

| Route | Model pin | Fallback |
|-------|-----------|----------|
| triage | TODO(AGENT) | |
| reason | TODO(AGENT) | |
| extract | TODO(AGENT) | |
| judge | TODO(AGENT) | |

## Options considered

| Option | Pros | Cons |
|--------|------|------|
| Single frontier model | Simple | Costly; overkill for classify |
| Routed small+frontier | Cost/latency wins | More eval surface |
| Multi-provider | Resilience | Consistency/eval burden |

## Consequences

- Pin versions; re-eval on swap
- Record model id on every span
- Judge models must be calibrated if used for gates

## References

- `contracts/model-gateway.md`
- `evaluation/strategy.md`
