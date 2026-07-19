# Checklist: Production Readiness

Must all be true before launch approval.

## Product & architecture

- [ ] Problem brief complete
- [ ] Risk classification signed
- [ ] Architecture + trust boundaries documented
- [ ] ADRs for orchestration, memory, routing decided

## Contracts

- [ ] Agent loop budgets set
- [ ] Tool manifest complete (schemas, tiers, idempotency)
- [ ] Approvals contract implemented for T1/T2
- [ ] State/durability tested (crash + resume)

## Security

- [ ] Security checklist signed
- [ ] Threat model residual risks accepted or mitigated

## Evaluation

- [ ] Capability thresholds met
- [ ] Safety critical = 0 failures
- [ ] CI regression gate enabled

## Operations

- [ ] SLOs + alerts live
- [ ] Runbook + IR published
- [ ] Canary + rollback tested
- [ ] Cost budgets + quotas set
- [ ] Kill switch drill done

## Hygiene

- [ ] No critical unresolved `TODO(AGENT)` in contracts/checklists
- [ ] Versions pinned (code, prompts, tools, models, policy)
- [ ] Launch approval filled

**Sign-off:** TODO(AGENT)  
**Date:** TODO(AGENT)
