# Contract: Observability Fields

Align with OpenTelemetry GenAI conventions where possible. Conventions evolve; pin a version.

## Required spans / operations

| Operation | Records |
|-----------|---------|
| `invoke_agent` / run | run id, agent name/version, outcome |
| model / `chat` | model, tokens, latency, finish reason |
| `execute_tool` | tool name, latency, error type, approval id |
| retrieval (if any) | source, hit count, latency |

## Correlation

- `conversation.id` / `run.id`
- `tool.call.id`
- `tenant.id` / `user.id` (as allowed by privacy policy)
- `agent.id` / version
- Policy decision: allow / deny / approve

## Metrics floor

- Operation duration histograms
- Token usage
- Cost estimates
- Tool success/error rates
- Approval latency
- Budget exhaustion count
- Safety guardrail triggers

## Content capture policy

**Default: off** for prompts, completions, raw tool args/results.

Opt-in only with:

- Redaction (secrets/PII)
- Access control
- Short retention
- Legal basis

## Audit (immutable) for side effects

Who / what / when / why / args hash / destination / outcome / approval id.
