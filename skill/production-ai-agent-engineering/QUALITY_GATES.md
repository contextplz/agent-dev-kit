# Quality Gates

Hard exit criteria. Coding agents must not claim a phase complete or the system
production-ready unless the matching gate passes.

## Gate G0 — Discovery complete

- Problem brief has goal, non-goals, users, metrics
- Risk/autonomy tier assigned
- Data inventory started (classes + systems)
- Workflow vs agent decision recorded

**Fail if:** “build an agent” with no metrics or risk tier.

## Gate G1 — Architecture ready

- System overview + trust boundaries documented
- ADRs for orchestration, memory, model routing exist
- Component list maps to template architecture (gateway, context, planner, tools, verifier, state)

**Fail if:** multi-agent or heavy memory chosen without rationale.

## Gate G2 — Security baseline

- Threat model covers injection, excessive agency, exfil, tool abuse, supply chain
- Policy enforcement points are outside the model
- Approval strategy for T1/T2 tools defined
- Kill switch / credential revoke path defined

**Fail if:** write tools ship without least privilege or HITL plan.

## Gate G3 — Contracts ready

- Agent loop: stop conditions, budgets, observation format
- Every tool: schema, permissions, errors, idempotency, timeout
- Context pipeline: retrieve → filter → rank → compress → assemble
- If memory: lifecycle + conflict + isolation rules
- Observability field contract defined

**Fail if:** side-effecting tools lack idempotency strategy.

## Gate G4 — Vertical slice works

- One happy path E2E with traces
- One failure path recovers, retries safely, or escalates
- Correlation ids present (conversation/run/tool call)
- Default telemetry excludes secrets/PII content

**Fail if:** only demo happy path with no failure handling.

## Gate G5 — Eval gate

- Capability suite with thresholds and owner
- Safety/adversarial suite (injection, misuse, exfil attempts)
- Trace/trajectory grading for tool choice and policy
- CI (or documented equivalent) blocks merge on regression

**Fail if:** “looks good in chat” is the only evidence.

## Gate G6 — Reliability & edge cases

- Retries, timeouts, circuit breakers, fallbacks documented and tested
- Duplicate delivery / crash recovery handled
- Context overflow strategy exists
- Failure-modes table reviewed

**Fail if:** unbounded retries or loops.

## Gate G7 — Production readiness

Complete `template/checklists/production-readiness.md`, including:

- SLOs + alerts
- Runbook + incident response
- Rollback / canary plan
- Launch approval signed
- No unresolved critical `TODO(AGENT)` in contracts/checklists

**Fail if:** any critical checklist item open.

## Gate G8 — Continuous improvement armed

- Trace sampling → feedback → eval update path documented
- Versioning for prompts/tools/workflows/models
- Re-eval required on material changes

## Claiming “production-ready”

Allowed only when **G0–G7** pass. G8 may be “armed” rather than mature, but the
flywheel must be specified.

## Partial delivery language

When gates fail, use precise status:

- “MVP vertical slice (G4), not production”
- “Hardened staging candidate (G5–G6), launch blocked on G7”
- Never: “production-ready pending evals”
