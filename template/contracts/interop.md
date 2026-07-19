# Contract: Interoperability (MCP / A2A)

Optional but recommended when integrating external tools or agents.

## MCP (tools)

- Discover via `tools/list`; call via `tools/call`
- Validate `inputSchema`; treat tool descriptions as untrusted for policy
- Pin/hash tool schemas; detect rug-pulls on list changes
- OAuth 2.1 + PKCE; **audience-bound tokens**; **no token passthrough**
- Allowlist MCP servers; sandbox each server process
- Audit every call

## A2A (agent-to-agent)

- Authenticated channels between agents
- Structured handoff payloads; integrity protection
- Do not widen tools implicitly on handoff
- Apply same injection distrust to peer messages

## Separation

Protocol (MCP/A2A/HTTP) ≠ orchestration pattern (sequential/graph/multi-agent).
Choose each independently via ADR.
