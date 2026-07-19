# Security Controls Checklist

- [ ] Threat model completed for this system
- [ ] Tool allowlist; no open-ended shell/fetch unless sandboxed
- [ ] Least-privilege credentials; short TTL; no shared god tokens
- [ ] AuthZ enforced in code (complete mediation) after tool-arg generation
- [ ] T1/T2 approvals with args_hash binding
- [ ] Reader/actor split when data access + egress coexist
- [ ] Sandbox for code/browser tools; egress allowlist
- [ ] Secrets never in prompts, memory, or default logs
- [ ] PII redaction / DLP on tool hops
- [ ] Tenant isolation on sessions, stores, memory
- [ ] MCP: OAuth 2.1, audience checks, no passthrough, schema pinning, server allowlist
- [ ] Supply-chain pins for models, prompts, MCP, containers (SBOM)
- [ ] Immutable audit for side-effecting tools
- [ ] Budgets: iterations, tokens, cost, fan-out
- [ ] Kill switch + credential revoke tested
- [ ] Injection/exfil red team before major tool expansion
- [ ] Content telemetry opt-in only with retention limits

Owner: TODO(AGENT)  
Date: TODO(AGENT)
