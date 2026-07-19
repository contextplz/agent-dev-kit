# Multi-Agent Guidance

Default to a **single agent**. Add multiple agents only when evals show clear gains.

## When multi-agent helps

- Distinct expertise with disjoint tool sets
- Parallel research with summary aggregation
- Separating untrusted reading from privileged acting

## When it hurts

- Shared mega-toolbox across agents
- Free-form peer trust
- Handoff loops without caps
- Context loss across specialists

## Required design elements

| Element | Spec |
|---------|------|
| Roles | Name, goal, tools, model, policy |
| Handoff schema | Structured payload; filter/summarize |
| Shared state | What is visible to whom |
| Routing | Triage rules + evals |
| Caps | `max_handoffs`, timeouts, cost budget |
| Trust | Authn between agents; no implicit privilege widening |

## Patterns

1. **Handoffs** — transfer control to specialist (narrow tools)
2. **Agents-as-tools** — supervisor calls specialist as a tool; keeps control
3. **Pipeline** — fixed stage agents (still a workflow)

Prefer agents-as-tools when you need supervision; prefer handoffs when specialists
should own the remainder of the session with explicit filters.

## Eval focus

- Wrong specialist routed
- Privilege escalation via handoff
- Infinite handoff ping-pong
- Missing context after transfer
