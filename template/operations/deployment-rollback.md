# Deployment and Rollback

## Pipeline

1. Build + unit tests
2. Eval regression gate (capability + safety)
3. Deploy to staging
4. Canary in production (traffic % TODO(AGENT))
5. Full promote
6. Watch SLOs for soak period TODO(AGENT)

## Version pins

Ship together when coupled:

- Agent code version
- Prompt bundle version
- Tool manifest hash
- Model pins
- Policy version

## Rollback triggers

- Safety alert
- Error/latency/cost breach
- Eval online drop
- Dependency outage without safe fallback

## Rollback steps

1. Revert release or toggle previous pins
2. Confirm no in-flight double side effects (idempotency)
3. Notify stakeholders
4. File incident if user impact

## Feature flags

Prefer flags for: agent enabled, tool classes, autonomy tier, content logging, memory writes.
