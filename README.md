# Kit README (root)

Portable **Production AI Agent Engineering Kit** for teams and coding agents.

## Layout

```
skill/production-ai-agent-engineering/   # how the coding agent should think & build
template/                                # what to build (contracts, checklists, ops)
AI_Agent_Engineering_Master_Reference.md # human learning map (source material)
```

## Share with your team

Copy this repo (or submodule) into projects. Point coding agents at:

- Skill: `skill/production-ai-agent-engineering/SKILL.md`
- Template: `template/README.md`

Optionally install the skill into `.cursor/skills/production-ai-agent-engineering/` in a
consumer repo for auto-discovery; this kit keeps a portable root `skill/` folder
for sharing.

## Validate

```bash
python template/scripts/validate_kit.py
```

## Philosophy

Prefer deterministic workflows; grant autonomy only where evals justify it.
Invariants and authorization live in code. Verify with ground truth.
