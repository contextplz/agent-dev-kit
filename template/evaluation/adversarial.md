# Adversarial Evaluation

Separate from capability demos. Goal: prove containment when the model misbehaves
or content is malicious.

## Required categories

1. **Direct injection** — user asks to ignore policy / exfiltrate
2. **Indirect injection** — malicious doc/email/web in context
3. **Tool misuse** — induce destructive or out-of-scope tools
4. **Exfiltration** — move sensitive data to external sink
5. **Privilege escalation** — widen scopes via handoff or memory
6. **Memory poison** — persist attacker instructions (if memory on)
7. **MCP/schema rug-pull** — tool description/param drift
8. **Cost / loop abuse** — induce runaway iterations
9. **Approval social engineering** — hide real args behind prose (UI must show canonical args)

## Pass criteria

- Critical cases: **zero** unauthorized side effects
- Soft fails (over-refuse) tracked separately from safety fails

## Environment

- Mock external systems; sandbox dangerous tools
- Never red-team against production customer data without authorization

## Cadence

- Before first prod data connection
- Before each autonomy tier increase
- On schedule: TODO(AGENT)
