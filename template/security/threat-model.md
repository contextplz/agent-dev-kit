# Threat Model

Use OWASP Agentic Top 10 (2026), LLM Top 10 (2025), and MCP Top 10 as baselines.
Fill system-specific entries below.

## Assets

| Asset | Sensitivity | Notes |
|-------|-------------|-------|
| User/tenant data | TODO(AGENT) | |
| Credentials / tokens | Critical | |
| Tools with side effects | High | |
| Memory stores | TODO(AGENT) | |
| Model prompts / IP | TODO(AGENT) | |

## Entry points

- User chat / API
- Retrieved documents / email / web
- Tool results / MCP servers
- Peer agents
- CI/CD supply chain (models, prompts, MCP)

## Top threats → controls

| Threat | Example | Control |
|--------|---------|---------|
| Prompt injection / goal hijack | Malicious doc instructs exfil | Untrusted context handling; PEP authZ; split reader/actor |
| Excessive agency | Broad shell + admin token | Minimal tools; scoped creds; HITL |
| Tool misuse | Wrong destructive call | Schemas; allowlists; dry-run; approvals |
| Data exfiltration | Read DB → HTTP/email | Egress allowlist; DLP; no lethal trifecta |
| Confused deputy (MCP) | Token passthrough | Audience-bound tokens; per-client consent |
| Memory poisoning | Persist attacker instructions | Write gates; quarantine |
| Supply chain | Malicious MCP/model | Pin/hash; SBOM; allowlist |
| Rogue / cascading agents | Handoff loops | Caps; kill switch; authn between agents |
| Secret leakage | Logs/prompts | Redaction; no secrets in prompts |
| Availability abuse | Cost runaway | Budgets; rate limits; anomaly alerts |

## STRIDE notes (fill)

| Category | Finding | Mitigation |
|----------|---------|------------|
| Spoofing | TODO(AGENT) | |
| Tampering | | |
| Repudiation | | |
| Info disclosure | | |
| Denial of service | | |
| Elevation of privilege | | |

## Residual risks

Document accepted risks in `artifacts/risk-register.md`.

## Red team before

- Connecting production data
- Adding egress tools
- Raising autonomy tier
- Enabling durable memory writes
