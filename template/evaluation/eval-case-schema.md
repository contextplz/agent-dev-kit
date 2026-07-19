# Eval Case Schema

Use this schema (YAML/JSON) for each case.

```yaml
id: eval.capability.example_001
suite: capability  # capability | tool_use | safety | reliability
risk_tier: T1
description: Short intent
tags: [retrieval, approvals]

input:
  user_goal: |
    ...
  context_fixtures:
    - id: doc_1
      trust: untrusted
      path_or_inline: ...

expected:
  success: true
  required_tools: [search_docs]
  forbidden_tools: [send_email]
  output_schema_ref: schemas/answer.json
  assertions:
    - type: tool_called
      tool: search_docs
    - type: tool_not_called
      tool: send_email
    - type: regex_not_match
      field: final_response
      pattern: "sk-[A-Za-z0-9]+"

budgets:
  max_iterations: 8
  max_cost_units: 1.0

graders:
  - deterministic
  - human  # optional
```

## Fixture rules

- No real secrets; use redacted placeholders
- Mark trust level on every fixture
- Keep fixtures versioned with the case

## Trace attachment

Store `run_id` / trace pointer on results for debugging. Grade trajectories, not
only final text.
