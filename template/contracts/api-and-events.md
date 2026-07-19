# Contract: API and Events

## Synchronous API (typical)

| Endpoint idea | Purpose |
|---------------|---------|
| `POST /runs` | Start run with goal + session |
| `GET /runs/{id}` | Status, budgets, last error |
| `POST /runs/{id}/cancel` | Cancel |
| `POST /runs/{id}/approvals/{approval_id}` | allow/deny/edit |
| `GET /runs/{id}/events` | SSE/websocket stream |

Exact paths are project-specific; preserve semantics.

## Run states

`queued` → `running` → `awaiting_approval` → `running` → `succeeded` | `failed` | `cancelled` | `escalated`

## Event types (minimum)

- `run.started` / `run.completed` / `run.failed`
- `model.completed` (usage)
- `tool.planned` / `tool.completed` / `tool.failed`
- `approval.requested` / `approval.resolved`
- `guardrail.triggered`

## Auth

- Authenticate caller
- Authorize run access by tenant/user
- Service-to-service mTLS or signed tokens for workers

## Idempotency

`POST /runs` accepts `Idempotency-Key` to dedupe client retries.
