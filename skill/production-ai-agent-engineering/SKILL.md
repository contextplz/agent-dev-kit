---
name: production-ai-agent-engineering
description: >-
  Guides coding agents to design and build production-grade AI agents using
  evidence-driven engineering: workflow-vs-agent decisions, tool contracts,
  context engineering, durable state, security, evals, and observability.
  Use when building AI agents, agent loops, tool orchestration, multi-agent
  systems, agent evals, threat models, or production agent architectures.
---

# Production AI Agent Engineering

Instructs a coding agent how to **think, decide, and build** production AI agents.
Normative specs live in the sibling `template/` folder. Do not invent architecture
from memory when a template contract exists.

## When to apply

Apply when the user asks to build, harden, review, or ship an AI agent, agentic
workflow, tool-using LLM system, multi-agent setup, or production agent stack.

Do **not** treat a chatbot, single-shot prompt, or RAG Q&A demo as a production
agent unless the user explicitly expands scope.

## Non-negotiables

1. Prefer **deterministic workflows**; grant LLM control only where paths cannot be hardcoded and evals justify autonomy.
2. Keep **business invariants in code**, not prompts.
3. Treat every **tool as unreliable**; schema-validate inputs/outputs; assume at-least-once delivery.
4. **Never delegate authorization to the model**; enforce policy after tool-arg generation.
5. Bound every loop: max iterations, timeouts, cost/token budgets, escalation paths.
6. Persist state for long-running or HITL work; use **idempotency keys** for side effects.
7. Require **human approval** for irreversible, high-cost, or externally visible writes until risk is accepted.
8. Verify with ground truth (tests, schemas, tool results, graders)—not self-critique alone.
9. Ship **evals and traces before calling anything production-ready**.
10. Default telemetry to metadata; redact secrets/PII; opt-in content capture only.

## Intake (ask before coding)

Collect or infer:

| Field | Why |
|-------|-----|
| Goal + non-goals | Scope control |
| Success metrics | Eval design |
| Risk / autonomy tier | HITL, sandbox, least privilege |
| Data classes (PII, secrets, tenant) | Isolation + redaction |
| Tools / side effects | Contracts + approvals |
| Latency / cost / SLO | Model routing + budgets |
| Compliance constraints | Governance artifacts |
| Workflow vs agent justification | Avoid over-agentification |

If risk is unclear, assume **higher risk** until proven otherwise.

## Decision order

1. Workflow vs agent vs hybrid → [DECISION_GUIDE.md](DECISION_GUIDE.md)
2. Single agent vs specialists → same guide
3. Memory needed? (default: no durable memory until justified)
4. Tool surface minimal set → template tool contract
5. Autonomy tier + approval gates
6. Model routing (small for triage/guardrails; frontier for hard reasoning)
7. Persistence / durable execution needs
8. Eval + observability plan before broad implementation

## Build phases (gates)

Follow [BUILD_WORKFLOW.md](BUILD_WORKFLOW.md). Summary:

```
Discovery → Architecture/ADRs → Threat model → Contracts
  → Vertical slice → Evals → Hardening → Deploy → Improve
```

**Do not skip** threat model, contracts, or evals for production claims.
**Do not** implement the full system before a thin vertical slice that can be traced and graded.

## How to use the template

1. Copy or reference repo `template/` into the target project.
2. Fill `template/product/` and open ADRs for orchestration, memory, routing.
3. Complete contracts under `template/contracts/` before writing app code.
4. Fill security + eval artifacts; fail quality gates if incomplete.
5. Map each phase to files via [REFERENCE_MAP.md](REFERENCE_MAP.md).

## Verification behavior

After each meaningful change:

- Run or define evals for the changed behavior
- Check tool selection/args on representative traces
- Confirm stop conditions and budget caps still hold
- Confirm irreversible actions still require approval/policy
- Refuse "production-ready" if [QUALITY_GATES.md](QUALITY_GATES.md) fails

## Escalation / refuse patterns

See [ANTI_PATTERNS.md](ANTI_PATTERNS.md). Escalate to the user when:

- Autonomy requested without eval evidence
- Write tools without least privilege or approvals
- Secrets in prompts/logs/memory
- Unbounded loops or open shell/network without sandbox
- Multi-agent mesh without trust boundaries

## Production-ready claim criteria

Only claim production-ready when all of these are true:

- [ ] Architecture + ADRs recorded
- [ ] Threat model addressed (injection, agency, exfil, supply chain)
- [ ] Tool manifests with schemas, permissions, idempotency
- [ ] Durable state / recovery for long runs or HITL
- [ ] Capability + safety evals with regression gate
- [ ] Observability (agent/model/tool spans) + audit for side effects
- [ ] Rollback / kill switch / incident runbook
- [ ] No unresolved critical `TODO(AGENT)` in contracts or checklists

## Progressive disclosure

- Workflow detail: [BUILD_WORKFLOW.md](BUILD_WORKFLOW.md)
- Architecture choices: [DECISION_GUIDE.md](DECISION_GUIDE.md)
- Exit criteria: [QUALITY_GATES.md](QUALITY_GATES.md)
- Failures to refuse: [ANTI_PATTERNS.md](ANTI_PATTERNS.md)
- Skill step → template path: [REFERENCE_MAP.md](REFERENCE_MAP.md)
