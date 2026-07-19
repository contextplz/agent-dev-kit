# Contract: Context Pipeline

Context is a finite attention budget. Assemble the **smallest high-signal** set each turn.

## Pipeline

```
Raw sources → Retrieve → Filter → Rank → Compress → Assemble prompt
```

## Sources (declare)

| Source | Freshness | Trust | Max tokens |
|--------|-----------|-------|------------|
| Conversation | live | user | TODO(AGENT) |
| Retrieval / RAG | TODO(AGENT) | untrusted | |
| Tools results | live | untrusted | |
| Memory | TODO(AGENT) | untrusted until gated | |
| Policy snippets | versioned | trusted | |

## Retrieve

- Prefer just-in-time retrieval over preloading corpora
- Hybrid search when keyword + semantic both matter
- Attach provenance ids to every chunk

## Filter

- Drop low-relevance, expired, wrong-tenant, secret-bearing (unless allowed & redacted)
- Strip or wrap instruction-like content from untrusted sources

## Rank

- Relevance × freshness × authority × diversity
- Cap top-k by token budget

## Compress

- Summarize old turns; keep recent raw turns
- Clear bulky tool payloads after consumption; keep pointers
- Sub-agents return summaries (target ~1–2k tokens), not raw traces

## Assemble

Order suggestion:

1. System policy
2. Tools (minimal / retrieved subset)
3. Hard constraints / schemas
4. Compressed history
5. Retrieved evidence with provenance
6. Current user goal

## Budgets

| Budget | Value |
|--------|-------|
| Total context tokens | TODO(AGENT) |
| Tools definitions | TODO(AGENT) |
| History | TODO(AGENT) |
| Retrieved evidence | TODO(AGENT) |

## Anti-patterns

- Dumping entire tool catalogs
- Unlimited history
- Mixing trusted policy with untrusted docs without delimiters
