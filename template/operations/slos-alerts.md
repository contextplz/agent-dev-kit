# SLOs and Alerts

## SLOs (fill)

| SLO | Target | Window |
|-----|--------|--------|
| Availability (successful API) | TODO(AGENT) | 30d |
| Task success (online sample) | TODO(AGENT) | 7d |
| p95 end-to-end latency | TODO(AGENT) | 7d |
| Error budget tool failures | TODO(AGENT) | 7d |
| Critical safety events | 0 | 30d |
| Cost per successful task | TODO(AGENT) | 7d |

## Alerts (minimum)

| Alert | Condition | Severity |
|-------|-----------|----------|
| Safety violation | Any critical | Page |
| Kill-switch worthy anomaly | Burst egress / secret-shaped args | Page |
| Error rate | > threshold | Ticket/page |
| Latency | p95 breach | Ticket |
| Cost | Daily burn > threshold | Ticket |
| Eval regression in prod sample | Drop > threshold | Ticket |
| Schema rug-pull | MCP tools/list hash change | Page |

## Dashboard panels

- Runs by state
- Tokens / cost
- Tool success by tool
- Approvals pending/age
- Guardrail triggers
- Budget exhaustions
