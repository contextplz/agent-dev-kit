# Build Workflow

Ordered phases for implementing a production AI agent. Exit each phase only when
its gate passes. Point to `template/` for normative content; this file is process only.

## Phase 0 — Discovery

**Do**

- Capture goal, non-goals, users, success metrics, constraints
- Classify risk / autonomy tier (read-auto / write-confirm / irreversible-dual-control)
- Inventory data classes, tools, external systems, tenants
- Decide workflow vs agent vs hybrid ([DECISION_GUIDE.md](DECISION_GUIDE.md))

**Artifacts**

- `template/product/problem-brief.md`
- `template/product/risk-classification.md`
- `template/artifacts/data-inventory.md`

**Exit**

- [ ] Problem and non-goals written
- [ ] Risk tier assigned with rationale
- [ ] Success metrics are measurable

## Phase 1 — Architecture & ADRs

**Do**

- Sketch control flow (workflow graph with optional agent nodes)
- Define component boundaries: gateway, context, planner, tools, verifier, state
- Record ADRs for orchestration, memory, model routing
- Prefer single agent until evals force specialization

**Artifacts**

- `template/architecture/system-overview.md`
- `template/architecture/trust-boundaries.md`
- `template/adr/ADR-001-orchestration-style.md`
- `template/adr/ADR-002-memory-store.md`
- `template/adr/ADR-003-model-routing.md`

**Exit**

- [ ] Diagram + trust boundaries exist
- [ ] ADRs chose options with trade-offs
- [ ] No framework lock-in without ADR

## Phase 2 — Threat Model

**Do**

- Map OWASP agentic / LLM / MCP risks to this design
- Identify prompt injection paths, confused deputy, exfil, excessive agency
- Define policy enforcement points outside the model
- Define sandbox, egress allowlists, approval gates

**Artifacts**

- `template/security/threat-model.md`
- `template/artifacts/risk-register.md`
- `template/security/controls-checklist.md`

**Exit**

- [ ] Top threats listed with controls
- [ ] Irreversible actions have HITL or dual control
- [ ] Kill switch / revoke path defined

## Phase 3 — Contracts

**Do**

- Spec agent loop stop conditions and budgets
- Spec tool ACI: names, schemas, errors, permissions, idempotency
- Spec context pipeline and (if any) memory lifecycle
- Spec API/events, approvals, observability fields

**Artifacts**

- All files under `template/contracts/`
- `template/artifacts/tool-manifest.md`
- `template/artifacts/agent-manifest.md`

**Exit**

- [ ] Every tool has schema + permission + error semantics
- [ ] Loop bounds documented
- [ ] Side-effecting tools have idempotency strategy

## Phase 4 — Vertical Slice

**Do**

- Implement one end-to-end path (happy path + one failure)
- Wire tracing for agent / model / tool spans
- Keep tools minimal; no premature multi-agent
- Prefer thin harness over heavy framework opacity

**Exit**

- [ ] One traced run succeeds and one failure recovers or escalates
- [ ] Logs/traces correlate by conversation/run id
- [ ] No secrets in default telemetry

## Phase 5 — Evals

**Do**

- Build golden tasks from real failures and requirements
- Separate capability evals from safety/adversarial evals
- Add trajectory/trace graders (tool choice, args, policy)
- Gate CI on regression suite

**Artifacts**

- `template/evaluation/rubric.md`
- `template/evaluation/eval-case-schema.md`
- `template/artifacts/eval-plan.md`
- `template/artifacts/eval-cases/` (or equivalent)

**Exit**

- [ ] Capability + safety suites exist
- [ ] Thresholds and owners defined
- [ ] Failing eval blocks “done”

## Phase 6 — Hardening

**Do**

- Retries with backoff, circuit breakers, fallbacks
- Idempotency and compensation for side effects
- Context compaction / budgets
- Rate limits, quotas, sandbox proof
- Red team injection / exfil / tool misuse

**Artifacts**

- `template/edge-cases/failure-modes.md`
- `template/checklists/reliability.md`
- `template/checklists/security.md`

**Exit**

- [ ] Reliability checklist signed
- [ ] Security checklist signed
- [ ] Known edge cases have mitigations or accepted risk

## Phase 7 — Deploy

**Do**

- Canary / progressive rollout
- SLOs, alerts, dashboards
- Runbooks, rollback, kill switch drill
- Launch approval filled

**Artifacts**

- `template/operations/runbook.md`
- `template/operations/slos-alerts.md`
- `template/artifacts/launch-approval.md`
- `template/checklists/production-readiness.md`

**Exit**

- [ ] Production-readiness checklist complete
- [ ] Launch approval signed
- [ ] Rollback tested

## Phase 8 — Continuous Improvement

**Do**

- Sample online traces → human/model feedback → new evals
- Version prompts, tools, workflows; pin models
- Re-eval after model/tool/prompt changes
- Update ADRs when architecture changes

**Exit**

- [ ] Improvement flywheel documented
- [ ] Change log and versioning process exist

## Parallelism rules

Safe to parallelize after Phase 1:

- Threat model (Phase 2) with early contract drafts (Phase 3)
- Eval case authoring with vertical slice (Phases 4–5)

Never parallelize “claim production-ready” with unfinished Phases 2, 5, or 7.
