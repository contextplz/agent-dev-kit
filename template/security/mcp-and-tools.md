# MCP and Tool Security

## Must-do

1. Allowlist MCP servers / tool providers
2. OAuth 2.1 + PKCE; validate token audience; **forbid token passthrough**
3. Per-client consent on OAuth-proxy MCP servers
4. Pin/hash tool schemas; alert on unexpected `tools/list` drift
5. Sandbox servers: filesystem/network/process allowlists; block SSRF/`file://`/metadata
6. Validate all tool args server-side; least privilege scopes per tool
7. Immutable audit of every invocation
8. Rate limits and quotas per principal

## Tool abuse mitigations

| Risk | Mitigation |
|------|------------|
| Excessive functionality | Narrow tools; remove unused |
| Excessive permissions | Task-scoped short-lived creds |
| Excessive autonomy | Tiered HITL |
| Hallucinated calls | Schema + allowlist; ignore unknown tools |
| Destructive chaining | Step-up auth; preview |

## References

- MCP security best practices
- OWASP MCP Top 10
- OWASP secure MCP server development guide

See `SOURCES.md`.
