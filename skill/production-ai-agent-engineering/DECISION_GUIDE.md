# Decision Guide

Use these trees before writing code. Record the choice in an ADR when it affects
architecture. Defaults favor simplicity and control.

## 1. Workflow vs agent vs hybrid

```
Is the happy path a fixed sequence you can enumerate?
  YES → Prefer deterministic workflow (code owns control flow)
  NO  → Continue

Do you need dynamic tool choice + recovery from unknown branches?
  YES → Agent or hybrid (model owns local control; code owns invariants)
  NO  → Workflow

Are side effects high-stakes (money, delete, external message, privilege)?
  YES → Hybrid: workflow gates + optional agent nodes; HITL on writes
  NO  → Agent OK if evals pass
```

**Default:** workflow graph with optional agent nodes.

**Anti-default:** open-ended autonomous agent for a checklistable process.

## 2. Single agent vs multi-agent

```
Does one narrow tool set + prompt cover the task?
  YES → Single agent
  NO  → Continue

Are roles truly specialized (research vs execute vs review)?
  YES → Multi-agent with explicit handoffs and shared session state
  NO  → Keep single; improve tools/prompts first
```

**Default:** single agent.

**Require for multi-agent:** handoff schema, shared memory policy, trust boundaries,
max handoffs, eval coverage for routing mistakes.

## 3. Planning style

| Situation | Choice |
|-----------|--------|
| Short reactive tasks | Reactive / ReAct loop |
| Clear subtasks | Task decomposition in code or structured plan |
| Long horizon, changing world | Dynamic replan + checkpoints |
| High cost of wrong plan | Tree/search or evaluator–optimizer before side effects |

**Principle:** plan only as far as needed; replan when assumptions break.

## 4. Memory

```
Does the task need cross-session facts or preferences?
  NO  → Session/thread state only (default)
  YES → Continue

Can retrieval (RAG/JIT) replace long-term memory?
  YES → Prefer retrieval over writable memory
  NO  → Add memory with write gates, freshness, conflict rules, tenant isolation
```

**Default:** no durable semantic/episodic memory.

**If memory:** define save/forget, scoring, poison resistance, PII rules.

## 5. Context strategy

Prefer smallest high-signal context each turn:

1. Tight system policy + tool subset
2. Just-in-time retrieval over dumping corpora
3. Compact / summarize long history
4. Clear stale tool results
5. Sub-agents return summaries, not raw traces

Avoid loading large tool catalogs; retrieve tools on demand when the set is large.

## 6. Tool design

```
Can this be a deterministic API called by code?
  YES → Prefer code/workflow over LLM tool choice
  NO  → Design ACI carefully

Is the tool overlapping another?
  YES → Merge or rename; remove ambiguity
  NO  → Keep; add enums, absolute paths, token-efficient returns
```

Every tool needs: name, description, JSON Schema, permission tier, error shape,
idempotency key policy, timeout.

## 7. Model routing

| Workload | Prefer |
|----------|--------|
| Classify, route, guardrail, extract | Small / cheap model |
| Hard reasoning, ambiguous planning | Frontier model |
| Structured validation | Deterministic code or schema validator first |
| Provider outage | Fallback model with re-eval |

Pin models; re-run evals after swaps.

## 8. Autonomy tier

| Tier | Examples | Controls |
|------|----------|----------|
| T0 Read-auto | Search, fetch public docs | Rate limits, egress allowlist |
| T1 Write-confirm | Draft email, update ticket | HITL with grounded arg diff |
| T2 Irreversible | Pay, delete, privilege change | Dual control + audit + dry-run |

Map every tool to a tier in the tool manifest.

## 9. Durability

```
Can the process die mid-flight (HITL wait, long tools, crash)?
  YES → Checkpoints + resume; do not replay completed expensive steps blindly
  NO  → In-process state may suffice for MVP only
```

Assume tool/activity execution is **at-least-once**. Idempotency keys from orchestrator.

## 10. Framework choice

Frameworks are optional accelerators. Choose via ADR:

- Need graph + interrupts → orchestration framework with durable checkpoints
- Need thin loop → SDK/harness with explicit state machine in your code
- Production rule → you must inspect prompts, tools, and traces; abandon opaque layers that hide them

Never let a framework dictate security or authZ.
