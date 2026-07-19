# Architecture Patterns

Patterns to compose. Prefer the simplest pattern that evals support.

## 1. Prompt chain (workflow)

Fixed sequence of LLM/code steps. No dynamic tool choice.

**Use when:** Decomposable, stable pipeline.

## 2. Routing

Classifier/router sends input to specialized handlers (code or agents).

**Use when:** Distinct intents with different tools/prompts.

## 3. Parallelization

Fan-out independent work; fan-in aggregate.

**Use when:** Subtasks share no write conflicts; cap concurrency.

## 4. Orchestrator–workers

Central planner assigns subtasks to workers; collects results.

**Use when:** Dynamic decomposition with clear aggregation.

## 5. Evaluator–optimizer

Generate → critique/grade → improve until threshold or cap.

**Use when:** Quality is measurable; side effects delayed until pass.

## 6. ReAct-style agent loop

Model reasons, selects tools, observes, repeats until stop.

**Use when:** Path cannot be hardcoded; environment feedback is reliable.

## 7. Hybrid graph (recommended default for production)

Deterministic nodes for auth, validation, approvals, writes; agent nodes for
open-ended reasoning. Durable checkpoints between nodes.

## Pattern selection checklist

- [ ] Happy path enumerable? → prefer workflow/hybrid
- [ ] Need dynamic tools? → agent node
- [ ] High-stakes writes? → never leave solely to open agent loop
- [ ] Eval shows simpler pattern fails? → only then add complexity

## Anti-pattern

One mega-agent with every tool and no workflow spine.
