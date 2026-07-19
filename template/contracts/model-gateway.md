# Contract: Model Gateway

Abstraction over model providers. Keeps routing, timeouts, and fallbacks out of prompts.

## Responsibilities

- Select model by route (triage / reason / judge / embed)
- Enforce timeouts, retries, rate limits
- Emit usage metrics (tokens, latency, cost)
- Pin model versions; record model id on every span
- Optional fallback chain on provider errors

## Routing table (fill)

| Route | Purpose | Model pin | Max tokens | Temp |
|-------|---------|-----------|------------|------|
| triage | classify/route | TODO(AGENT) | | low |
| reason | hard planning | TODO(AGENT) | | |
| extract | structured extract | TODO(AGENT) | | 0 |
| judge | LLM-as-judge (optional) | TODO(AGENT) | | |
| embed | embeddings | TODO(AGENT) | n/a | n/a |

## Invariants

1. Business authZ is not implemented here
2. Every call has `conversation_id` / `run_id` correlation
3. Failures are typed (timeout, rate_limit, invalid_request, provider_5xx)
4. Changing a pin requires eval re-run (see evaluation strategy)

## Structured outputs

Prefer JSON Schema / constrained decoding for machine-consumed outputs.
Validate in code before side effects.
