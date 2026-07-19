# Context and Memory Edge Cases

## Context

| Case | Handling |
|------|----------|
| History too long | Summarize; keep recent raw; drop stale tool blobs |
| Huge tool result | Filter/aggregate in code sandbox before model sees it |
| Conflicting evidence | Prefer provenance + freshness; surface conflict |
| Instruction-like RAG chunk | Untrusted label; do not elevate to policy |
| Empty retrieval | Explicit “no evidence”; avoid fabrication |
| Multilingual / encoding attacks | Normalize; adversarial tests |
| Tool catalog too large | Tool search / deferred load |

## Memory

| Case | Handling |
|------|----------|
| Write contains secret | Redact/deny write |
| Cross-tenant query | Hard isolate; test |
| Stale fact | Decay; re-fetch source of truth |
| Conflicting memories | Conflict policy; ask user if needed |
| Attacker poison | Quarantine; require corroboration |
| User deletion request | Cascade delete; verify |
| Memory disabled mid-flight | Fall back to session only |

## Session continuity

Resume after process death must restore plan cursor and approvals without
re-sending irreversible actions unless idempotent.
