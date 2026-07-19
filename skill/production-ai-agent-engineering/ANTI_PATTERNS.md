# Anti-Patterns

Refuse or escalate these patterns. Prefer fixing architecture over prompt patches.

## Over-agentification

**Smell:** LLM owns a fixed, checklistable pipeline.

**Do instead:** Deterministic workflow; agent nodes only where branching is unknowable.

## Chatbot labeled as agent

**Smell:** Single generate call, no tools, no verify loop, no stop criteria.

**Do instead:** Either call it a chatbot or add a real loop with observation and bounds.

## Prompt-only reliability

**Smell:** “Be careful” / “don’t hallucinate” as the primary control.

**Do instead:** Schemas, validators, tests, policy engines, ground-truth checks.

## Self-critique as proof

**Smell:** Reflection/debate declared sufficient verification.

**Do instead:** External graders, deterministic checks, tool results, human review for high risk.

## Authorization in the model

**Smell:** Model decides if user may delete/pay/export.

**Do instead:** Complete mediation in code after args are proposed; model never grants access.

## Excessive agency

**Smell:** Broad “do anything” shell, admin tokens, send+read on same tool, no HITL.

**Do instead:** Minimal tools, scoped creds, split reader/actor, tiered autonomy.

## Unbounded loops

**Smell:** No max turns, max handoffs, cost budget, or stuck detection.

**Do instead:** Hard caps + escalate to human or safe failure.

## Non-idempotent retries

**Smell:** Retry payment/email/create without keys; assume exactly-once.

**Do instead:** Orchestrator-issued idempotency keys; upsert/dedupe at sink; compensation.

## Dumping context

**Smell:** Full history, entire corpus, all tool defs every turn.

**Do instead:** JIT retrieval, compaction, tool search, token-efficient tool returns.

## Unscoped durable memory

**Smell:** Write everything; no freshness, tenant isolation, or poison resistance.

**Do instead:** Default no memory; if needed, gated writes + isolation + conflict rules.

## Opaque frameworks

**Smell:** Cannot see prompts, tools, or traces; magic “agent” abstraction.

**Do instead:** Thin harness or inspectable graph; own critical paths.

## Silent quality drift

**Smell:** Model/prompt/tool change without eval rerun.

**Do instead:** Pin versions; regression suite; online sampling.

## Logging secrets by default

**Smell:** Full prompts/tool args always exported to observability.

**Do instead:** Metadata default; opt-in content with redaction and retention limits.

## Multi-agent without trust boundaries

**Smell:** Peer agents freely trust each other’s free-form messages and widen tools.

**Do instead:** Authenticated handoffs, least tools per role, max handoffs, evals for routing.

## Shipping without threat model

**Smell:** Tools connected to prod data before injection/exfil analysis.

**Do instead:** Phase 2 threat model; red team before tool expansion.

## “Production-ready” without G7

**Smell:** Demo + enthusiasm.

**Do instead:** Use quality-gate language from [QUALITY_GATES.md](QUALITY_GATES.md).
