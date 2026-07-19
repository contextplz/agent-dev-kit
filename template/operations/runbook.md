# Operations Runbook

## Service overview

- **System:** TODO(AGENT)
- **Owners:** TODO(AGENT)
- **Tier:** TODO(AGENT)
- **Dashboards:** TODO(AGENT)
- **Logs/traces:** TODO(AGENT)

## Common tasks

### Start / stop / scale

TODO(AGENT)

### Disable a tool class

1. Feature-flag or config deny
2. Confirm audit shows denials
3. Notify owners

### Kill switch (agent)

1. Set global `agent.enabled=false` (or equivalent)
2. Revoke NHI credentials if compromise suspected
3. Drain in-flight runs safely
4. Preserve traces

### Replay / resume a run

1. Locate `run_id` + checkpoint
2. Confirm idempotency keys will prevent double side effects
3. Resume or clone with new key namespace if unsure

## Symptom → action

| Symptom | Check | Action |
|---------|-------|--------|
| Latency spike | Model + tool spans | Shed load; fallback model; scale workers |
| Cost spike | Token + tool metrics | Lower budgets; disable expensive tools |
| Error rate | Tool error types | Circuit-break bad dependency |
| Safety alert | Guardrail + audit | Kill switch; IR |
| Approval backlog | Approval latency | Page approvers; pause T1/T2 |

## Contacts

| Role | Contact |
|------|---------|
| On-call | TODO(AGENT) |
| Security | TODO(AGENT) |
| Model vendor | TODO(AGENT) |
