# Contract: Agent Loop

Normative control loop. Implementations may use any SDK if behavior matches.

## Loop

```
while not terminal:
  assemble_context()
  think_or_plan()          # model or deterministic planner
  decide_action()          # tool | respond | escalate | stop
  if tool:
    authorize_and_validate()
    maybe_approve()
    execute_with_idempotency()
    observe()
  verify_progress()
  update_state()
  if failed: recover_or_escalate()
```

## Terminal conditions (required)

At least one of:

- Goal success criteria met (verified)
- User cancel
- Human escalation complete
- `max_iterations` reached
- `max_cost_tokens` or wall-clock timeout reached
- Policy hard-deny
- Unrecoverable error

## Budgets (fill defaults)

| Budget | Default | Notes |
|--------|---------|-------|
| max_iterations | TODO(AGENT) | Hard stop |
| max_tool_calls | TODO(AGENT) | |
| max_handoffs | TODO(AGENT) | Multi-agent |
| wall_clock_timeout | TODO(AGENT) | |
| token/cost budget | TODO(AGENT) | |

## Observation format

Tool results must be structured and token-efficient:

```yaml
ok: true|false
error_type: null|retryable|validation|auth|not_found|fatal
message: short
data: ...   # minimal
provenance: source_id
```

## Recovery

| Failure | Strategy |
|---------|----------|
| Retryable tool error | Backoff + same idempotency key |
| Validation error | Repair once with schema feedback; else escalate |
| AuthZ deny | Do not retry; surface deny |
| Stuck (repeat same action) | Detect loop; escalate |
| Model outage | Fallback model or queue |

## Verification

Never treat first model text as success. Require:

- Schema validation for structured outputs
- Domain checks / tests where applicable
- Grader or deterministic assert for golden tasks
- HITL for T1/T2 until policy says otherwise

## Non-requirements

Reflection/self-critique alone does **not** satisfy verification.
