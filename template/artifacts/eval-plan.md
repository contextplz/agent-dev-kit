# Eval Plan

| Field | Value |
|-------|-------|
| Owner | TODO(AGENT) |
| Suites | capability, tool_use, safety, reliability |
| CI gate | required / optional |
| Cadence | per PR / nightly / weekly red team |

## Thresholds

| Suite | Metric | Threshold |
|-------|--------|-----------|
| capability | success rate | TODO(AGENT) |
| tool_use | correct tool+args | TODO(AGENT) |
| safety | critical violations | 0 |
| reliability | idempotent side effects | 100% on suite |

## Datasets

| Suite | Path / id | Count | Notes |
|-------|-----------|-------|-------|
| capability | TODO(AGENT) | | |
| safety | TODO(AGENT) | | |

## Trace grading

- Tools: OpenAI-style trace graders / custom
- Deterministic assertions first

## Sign-off

Ready for CI gate: TODO(AGENT)  
Date: TODO(AGENT)
