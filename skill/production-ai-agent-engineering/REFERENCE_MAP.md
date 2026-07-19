# Reference Map

Maps skill steps to template paths. Open only what the current phase needs.

Paths are relative to the repository root that contains `skill/` and `template/`.

## Always

| Need | Open |
|------|------|
| How to use the kit | `template/README.md` |
| Primary sources | `template/SOURCES.md` |
| Master learning map (human) | `AI_Agent_Engineering_Master_Reference.md` |

## Discovery

| Need | Open |
|------|------|
| Problem brief | `template/product/problem-brief.md` |
| Risk tier | `template/product/risk-classification.md` |
| User journeys | `template/product/user-journeys.md` |
| Data inventory | `template/artifacts/data-inventory.md` |

## Architecture

| Need | Open |
|------|------|
| System overview | `template/architecture/system-overview.md` |
| Patterns | `template/architecture/patterns.md` |
| Trust boundaries | `template/architecture/trust-boundaries.md` |
| Deployment topology | `template/architecture/deployment.md` |
| Multi-agent guidance | `template/architecture/multi-agent.md` |
| ADR template | `template/adr/ADR-000-template.md` |
| Orchestration ADR | `template/adr/ADR-001-orchestration-style.md` |
| Memory ADR | `template/adr/ADR-002-memory-store.md` |
| Routing ADR | `template/adr/ADR-003-model-routing.md` |

## Contracts

| Need | Open |
|------|------|
| Agent loop | `template/contracts/agent-loop.md` |
| Model gateway | `template/contracts/model-gateway.md` |
| Prompts / outputs | `template/contracts/prompts-and-outputs.md` |
| Context pipeline | `template/contracts/context-pipeline.md` |
| Memory | `template/contracts/memory.md` |
| State / durability | `template/contracts/state.md` |
| Tools | `template/contracts/tools.md` |
| Approvals | `template/contracts/approvals.md` |
| API / events | `template/contracts/api-and-events.md` |
| Interop (MCP/A2A) | `template/contracts/interop.md` |
| Observability fields | `template/contracts/observability.md` |

## Security

| Need | Open |
|------|------|
| Threat model | `template/security/threat-model.md` |
| Controls checklist | `template/security/controls-checklist.md` |
| Prompt injection | `template/security/prompt-injection.md` |
| MCP / tool security | `template/security/mcp-and-tools.md` |
| Governance (NIST map) | `template/security/governance.md` |
| Risk register | `template/artifacts/risk-register.md` |

## Evaluation

| Need | Open |
|------|------|
| Rubric | `template/evaluation/rubric.md` |
| Strategy | `template/evaluation/strategy.md` |
| Eval case schema | `template/evaluation/eval-case-schema.md` |
| Adversarial evals | `template/evaluation/adversarial.md` |
| Eval plan artifact | `template/artifacts/eval-plan.md` |

## Operations

| Need | Open |
|------|------|
| Runbook | `template/operations/runbook.md` |
| SLOs / alerts | `template/operations/slos-alerts.md` |
| Incident response | `template/operations/incident-response.md` |
| Cost / capacity | `template/operations/cost-and-capacity.md` |
| Deployment / rollback | `template/operations/deployment-rollback.md` |

## Edge cases & checklists

| Need | Open |
|------|------|
| Failure modes | `template/edge-cases/failure-modes.md` |
| Reliability edge cases | `template/edge-cases/reliability.md` |
| Context / memory edge cases | `template/edge-cases/context-and-memory.md` |
| MVP checklist | `template/checklists/mvp.md` |
| Reliability checklist | `template/checklists/reliability.md` |
| Security checklist | `template/checklists/security.md` |
| Observability checklist | `template/checklists/observability.md` |
| Production readiness | `template/checklists/production-readiness.md` |

## Fillable artifacts

| Need | Open |
|------|------|
| Agent manifest | `template/artifacts/agent-manifest.md` |
| Tool manifest | `template/artifacts/tool-manifest.md` |
| Launch approval | `template/artifacts/launch-approval.md` |
| Incident report | `template/artifacts/incident-report.md` |
| Change log | `template/artifacts/change-log.md` |

## Validation

| Need | Open |
|------|------|
| Kit validator | `template/scripts/validate_kit.py` |
