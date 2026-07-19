# Contract: Tools (ACI)

Tools are deterministic capabilities. Engineer them like APIs (Agent–Computer Interface).

## Required fields per tool

| Field | Description |
|-------|-------------|
| `name` | Stable, distinct, verb-oriented |
| `description` | When to use / when not |
| `input_schema` | JSON Schema; enums; avoid ambiguous free text |
| `output_schema` | Structured, token-efficient |
| `permission_tier` | T0 / T1 / T2 |
| `auth` | Credential scope, rotation |
| `timeout` | Hard timeout |
| `retry_policy` | Retryable errors only |
| `idempotency` | Key location + sink behavior |
| `side_effects` | none / read / write / irreversible |
| `sandbox` | Isolation requirements |
| `egress` | Allowlisted destinations |

## Error semantics

Return machine-readable errors the model can recover from:

- `validation` — fix args (do not blind retry)
- `retryable` — transient
- `auth` — do not retry without new credentials
- `not_found`
- `fatal` — escalate

Protocol note (MCP): execution errors may use `isError: true` so the model can recover.

## Design rules

1. Minimal overlapping tools
2. Prefer absolute paths / IDs over relative guesses
3. Split read vs write when exfil risk exists
4. Preview/dry-run for irreversible tools when feasible
5. Validate args in code **after** model proposes them; enforce PEP authZ there
6. Never pass through user OAuth tokens to arbitrary upstreams (confused deputy)

## Parallel calls

Only for independent reads; lock or serialize writes to the same resource.

## Catalog growth

When tools are many: tool search / deferred loading; do not stuff all definitions into context.
