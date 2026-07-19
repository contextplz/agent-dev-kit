# Trust Boundaries

Draw and enforce these boundaries in code and network policy.

## Planes

| Plane | Contents | Trust |
|-------|----------|-------|
| System policy | Instructions, safety rules, tool allowlists | Highest — code-controlled |
| User intent | Current user messages | Authenticated but untrusted for authZ |
| Retrieved data | RAG, web, email, docs, tool results | **Untrusted instructions** |
| Memory | Long-term notes | Untrusted until validated |
| Peer agents | Handoff messages | Authenticated channel; untrusted content |
| Tools / MCP | Schemas + executions | Authenticated servers; validate I/O |

## Rules

1. Never concatenate untrusted content into policy without clear delimiting and downstream policy checks.
2. Tool arguments proposed by the model are untrusted until schema + policy validation.
3. Authorization decisions happen in a policy enforcement point (PEP), not in the LLM.
4. Separate reader tools from actor tools when data + egress would enable exfiltration.
5. Tenant/user isolation on session, memory, and stores — no shared god tokens.

## Data flow (fill)

```
User → Gateway → Orchestrator → Model
                      ↓
                 Context (RAG/tools/memory)
                      ↓
                 Tool PEP → Sandbox/API
                      ↓
                 Audit / Response
```

Mark each arrow: auth required? PII? egress?

## Approval boundary

T1/T2 actions cross a human or dual-control boundary. Bind approval to
**canonical argument hash** + tool name + principal.

## Network boundary

- Default deny egress
- Allowlist destinations per tool
- Block cloud metadata and internal admin planes from sandboxes
