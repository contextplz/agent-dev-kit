# Production AI Agent Template

Framework-neutral blueprint for building production-grade AI agents. Copy or
submodule this folder into a project. Coding agents should follow
`skill/production-ai-agent-engineering/` and open files from this template on demand.

## What this is

- Normative **contracts**, **checklists**, **security**, **evals**, and **ops** specs
- Fillable **artifacts** and **ADRs**
- Not a vendor SDK and not a runnable app

## What this is not

- Not LangGraph / OpenAI Agents / PydanticAI lock-in (those may appear only as optional ADR options)
- Not a substitute for product requirements unique to your domain

## How to use

1. Copy `template/` into the target repo (keep paths or update the skill reference map).
2. Fill `product/` and open ADRs under `adr/`.
3. Complete `security/threat-model.md` before connecting privileged tools.
4. Fill `contracts/` before broad implementation.
5. Implement a vertical slice; add evals under `evaluation/` and `artifacts/`.
6. Pass checklists before launch; use `artifacts/launch-approval.md`.
7. Run `python template/scripts/validate_kit.py` from the kit root when editing the kit itself.

## Directory map

| Path | Purpose |
|------|---------|
| `product/` | Problem, risk, journeys |
| `architecture/` | System design, patterns, trust, deploy |
| `contracts/` | Normative interfaces and invariants |
| `security/` | Threats, controls, governance |
| `evaluation/` | Rubrics, strategy, schemas |
| `operations/` | Runbooks, SLOs, IR, cost |
| `edge-cases/` | Failure modes and mitigations |
| `checklists/` | MVP → production gates |
| `artifacts/` | Fillable manifests and records |
| `adr/` | Architecture decision records |
| `scripts/` | Kit validation |
| `SOURCES.md` | Primary-source bibliography |

## Design principles (normative)

1. Prefer workflows; add agency only when justified by evals.
2. Invariants and authZ live in code, not in the model.
3. Tools are APIs: schemas, permissions, idempotency, timeouts.
4. Context is a finite budget; curate the smallest high-signal set.
5. Assume at-least-once side effects; design for crash and duplicate delivery.
6. Verify with ground truth; self-critique is not sufficient.
7. Observability defaults to metadata; protect secrets and PII.
8. Version prompts, tools, workflows, and models; re-eval on change.

## Relationship to the master reference

Human learning order and module overview live in
`AI_Agent_Engineering_Master_Reference.md`. This template turns that into
buildable contracts and checklists, with production corrections (workflow-first,
authZ outside the model, idempotent retries, eval gates).
