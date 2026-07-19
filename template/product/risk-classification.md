# Risk Classification

Assign a tier before choosing autonomy and tools. When unsure, choose the higher tier.

## Impact dimensions

Score each 1 (low) – 5 (critical):

| Dimension | Score | Notes |
|-----------|-------|-------|
| Confidentiality (data exposure) | TODO(AGENT) | |
| Integrity (wrong writes) | TODO(AGENT) | |
| Availability (outage blast) | TODO(AGENT) | |
| Financial | TODO(AGENT) | |
| Safety / legal / reputational | TODO(AGENT) | |
| Autonomy breadth (tools × perms) | TODO(AGENT) | |

## Autonomy tiers

| Tier | Name | Allowed without human | Requires |
|------|------|----------------------|----------|
| T0 | Read-auto | Read-only, low-impact fetch | Egress allowlist, rate limits |
| T1 | Write-confirm | Drafts / reversible writes after approval | Grounded arg diff HITL |
| T2 | Irreversible | None for pay/delete/privilege/external send until approved | Dual control + audit + dry-run |

**Selected system tier:** TODO(AGENT) (`T0` / `T1` / `T2`)

**Rationale:** TODO(AGENT)

## Tool tier mapping (summary)

Every tool must map to a tier in `artifacts/tool-manifest.md`.

| Tool | Tier | Justification |
|------|------|---------------|
| TODO(AGENT) | | |

## Human-in-the-loop triggers

- [ ] High-risk actions (T1/T2)
- [ ] Confidence / grader below threshold
- [ ] Max iterations / budget exceeded
- [ ] Policy deny or anomaly
- [ ] User-requested takeover

## Residual risk acceptance

| Risk | Accepted? | Owner | Expiry |
|------|-----------|-------|--------|
| TODO(AGENT) | Y/N | | |
