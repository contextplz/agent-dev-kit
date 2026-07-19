# Incident Response

## Severities

| Sev | Example |
|-----|---------|
| SEV1 | Confirmed exfil, runaway irreversible actions, credential compromise |
| SEV2 | Safety near-miss, elevated error/cost, partial outage |
| SEV3 | Degraded quality without safety impact |

## SEV1 immediate actions

1. Kill switch / disable tools
2. Revoke tokens / rotate secrets
3. Freeze memory writes; quarantine suspicious entries
4. Preserve traces and audits (legal hold if needed)
5. Notify security + owners
6. Customer/disclosure per policy

## Forensics checklist

- [ ] Timeline of runs and tool calls
- [ ] Approvals (or bypass attempts)
- [ ] Prompt/context sources involved (if captured under policy)
- [ ] Egress destinations
- [ ] Model/prompt/tool versions
- [ ] Whether injection content is identifiable

## Recovery

1. Patch control (policy, tool scope, sandbox)
2. Add eval cases from the incident
3. Re-run adversarial suite
4. Gradual re-enable with canary
5. Postmortem (`artifacts/incident-report.md`)

## Do not

- Quietly re-enable without re-eval
- Delete all traces before forensics completes
