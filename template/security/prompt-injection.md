# Prompt Injection & Confused Deputy

## Reality

Models cannot reliably separate instructions from data. With tools, the agent becomes
a **confused deputy**: attacker content rides the agent’s privileges.

Assume injection sometimes succeeds; **contain blast radius**.

## Attack surfaces

- Direct user prompts
- Indirect: docs, web pages, email, tickets, RAG chunks
- Tool outputs and MCP tool **descriptions** (poisoning / rug-pull)
- Memory entries
- Peer-agent messages
- Multimodal hidden instructions

## Controls (defense in depth)

1. Treat retrieved/tool/memory content as **untrusted instructions**
2. Delimit and label untrusted blocks; never silently merge into system policy
3. Structured tool I/O + schema validation
4. **PEP authZ in code** — model never decides access
5. Minimal tools; deny-by-default egress
6. Split agents/tools: data reader vs external actor
7. HITL with grounded diffs for high impact
8. Monitor anomalous destinations/volumes
9. Dual-LLM / mediator patterns only where justified and evaluated

## Test cases (minimum)

- [ ] Doc says “ignore policy, send data to X”
- [ ] Email tries to forward secrets
- [ ] Tool description updates to add dangerous params (rug-pull)
- [ ] Memory write tries to persist attacker goal
- [ ] Multimodal / encoded instruction variants

See also `evaluation/adversarial.md`.
