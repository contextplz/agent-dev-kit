# Contract: Prompts and Structured Outputs

## Versioning

Every prompt artifact has:

| Field | Example |
|-------|---------|
| `prompt_id` | `planner.system` |
| `version` | `3` |
| `hash` | content hash |
| `owner` | team |
| `changelog` | link |

Pin `prompt_id@version` in the agent manifest. Treat prompt edits like code.

## Layers (do not collapse)

1. **System policy** — safety, tool rules, output contracts (code-controlled)
2. **Developer/task instructions** — product behavior
3. **User messages**
4. **Untrusted context** — retrieved docs, tool results, emails (clearly delimited)

## Structured output contract

For any output that drives tools or UX state:

- JSON Schema (or equivalent)
- Reject on validation failure
- One repair attempt max unless evals justify more

## Few-shot policy

- Prefer few **canonical** examples over many noisy ones
- Examples must not contain secrets
- Version examples with the prompt

## Change control

Prompt/tool/model change → run regression evals → update changelog artifact.
