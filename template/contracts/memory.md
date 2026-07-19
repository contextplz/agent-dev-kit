# Contract: Memory

**Default: do not add durable cross-session memory** until product need + risk controls exist.
Session/thread state is not the same as long-term memory.

## Memory types

| Type | Scope | Typical store | Risk |
|------|-------|---------------|------|
| Working | Current run | State / checkpoint | Low if bounded |
| Episodic | Past tasks | DB + embeddings | Poisoning, PII |
| Semantic | Facts | DB / graph / vector | Stale, wrong tenant |
| Procedural | How-to workflows | Versioned docs/code | Prefer code over memory |

## Lifecycle rules (if enabled)

1. **Write gates** — only save when policy allows; never silently store secrets
2. **Provenance** — who/what/when; source trust level
3. **Freshness** — timestamps; decay or revalidate
4. **Conflict resolution** — newer vs authoritative source policy
5. **Forget** — TTL, user deletion, tenant wipe, legal hold exceptions
6. **Isolation** — per tenant/user; no cross-tenant retrieval
7. **Poison resistance** — quarantine untrusted writes; integrity checks

## Retrieval

- Score by relevance × freshness × confidence
- Always show provenance to the orchestrator
- Prefer JIT retrieval of source systems over remembered secrets

## Explicit non-goals

- Memory as a junk drawer for full transcripts
- Letting untrusted tool output auto-promote to semantic facts
