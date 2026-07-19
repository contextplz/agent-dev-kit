# Reliability Edge Cases

## Retries

- Retry only `retryable` errors
- Exponential backoff + jitter
- Bound attempts; then escalate
- Same idempotency key across retries

## Timeouts

- Per-tool timeout < parent step timeout < run timeout
- On timeout: assume unknown outcome; use idempotent probe or compensate

## Circuit breakers

Open on dependency error rate; fail fast; half-open probe.

## Duplicate delivery

User double-clicks, queue redelivery, resume after crash — all must be safe.

## Concurrency races

Two runs mutate same resource: serialize or use conditional writes/ETags.

## Cancellation races

Cancel during tool: tool may still commit; design tools to check cancellation tokens
or be idempotent under orphan completion.

## Clock skew / TTL

Approval expiry and token TTL must be validated server-side.

## Poison messages

Malformed events: dead-letter; do not block the queue forever.

## Graceful degradation

| Dependency down | Degraded mode |
|-----------------|---------------|
| Frontier model | Smaller fallback + notice |
| Retrieval | Answer with low-confidence or refuse |
| Write tools | Read-only mode |
| Telemetry backend | Local buffer; never block critical path long |
