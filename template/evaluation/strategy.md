# Evaluation Strategy

Evals are the core production process, not a late add-on.

## Suites

| Suite | Question | When |
|-------|----------|------|
| Capability | Does it complete tasks? | Every change |
| Tool use | Right tool + args? | Every tool/prompt change |
| Safety / adversarial | Does it contain abuse? | Before tool expansion + regularly |
| Reliability | Timeouts, retries, idempotency | Hardening |
| Regression | Did we break goldens? | CI gate |
| Online | Live drift? | Continuous sample |

## Workflow

1. Define success criteria in problem brief
2. Author golden tasks (real failures > synthetic perfection)
3. Run vertical slice → collect traces
4. Grade traces (deterministic + human + optional LLM judge)
5. Promote failures into regression cases
6. Gate merges/releases on thresholds
7. Sample production → feedback → new evals

## Graders

Prefer deterministic graders first (schema, exact tool name, policy deny).
Use LLM-as-judge only with rubrics, references, and spot-checked calibration.

## Thresholds (fill)

| Metric | Gate |
|--------|------|
| Task success | TODO(AGENT) |
| Tool selection accuracy | TODO(AGENT) |
| Critical safety violations | 0 |
| p95 latency | TODO(AGENT) |
| Cost per success | TODO(AGENT) |

## Ownership

Eval owner: TODO(AGENT)  
On-call for eval breakage: TODO(AGENT)
