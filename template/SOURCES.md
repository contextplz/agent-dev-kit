# Sources

Primary references grounding this kit. Prefer standards and primary vendors over
secondary blogs. Dates are approximate publication/access anchors for 2025–2026 guidance.

## Architecture & agent design

| Source | URL | Use for |
|--------|-----|---------|
| Anthropic — Building Effective Agents | https://www.anthropic.com/engineering/building-effective-agents | Workflow vs agent, patterns, simplicity |
| Anthropic — Effective Context Engineering | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | Context budget, compaction, JIT retrieval |
| Anthropic — Writing Effective Tools | https://www.anthropic.com/engineering/writing-tools-for-agents | Tool ACI, eval-driven tool design |
| Anthropic — Advanced Tool Use | https://www.anthropic.com/engineering/advanced-tool-use | Tool search, programmatic tool calling |
| OpenAI — Practical Guide to Building Agents | https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/ | Guardrails, HITL, orchestration |
| OpenAI — Agent Evals | https://developers.openai.com/api/docs/guides/agent-evals | Trace grading, datasets, regression |
| OpenAI — Eval-Driven System Design | https://developers.openai.com/cookbook/examples/partners/eval_driven_system_design/receipt_inspection | Prototype → production via evals |
| OpenAI — Agentic Governance | https://developers.openai.com/cookbook/examples/partners/agentic_governance_guide/agentic_governance_cookbook | Policies, guardrails, handoffs |

## Interop

| Source | URL | Use for |
|--------|-----|---------|
| MCP Specification | https://modelcontextprotocol.io/specification/2025-11-25/index | Tool protocol |
| MCP Security Best Practices | https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices | Confused deputy, no token passthrough |
| MCP Authorization | https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization | OAuth 2.1, audience binding |
| A2A Protocol | https://a2aprotocol.org/ | Agent-to-agent interop |

## Security & governance

| Source | URL | Use for |
|--------|-----|---------|
| OWASP Top 10 Agentic Apps 2026 | https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ | Agentic threat baseline |
| OWASP Agentic Threats & Mitigations | https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/ | Threat taxonomy |
| OWASP LLM Top 10 2025 | https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ | LLM foundation risks |
| OWASP Excessive Agency | https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ | Functionality/permissions/autonomy |
| OWASP MCP Top 10 | https://owasp.org/www-project-mcp-top-10/ | MCP-specific risks |
| OWASP Secure MCP Server Guide | https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/ | MCP server hardening |
| NIST AI RMF 1.0 | https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf | GOVERN/MAP/MEASURE/MANAGE |
| NIST AI 600-1 GenAI Profile | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf | GenAI risk actions |
| NIST AI RMF hub | https://www.nist.gov/itl/ai-risk-management-framework | Framework entry |
| MITRE ATLAS | https://atlas.mitre.org/ | Adversary TTPs |

## Durability & reliability

| Source | URL | Use for |
|--------|-----|---------|
| Temporal — Idempotency & Durable Execution | https://temporal.io/blog/idempotency-and-durable-execution | At-least-once, keys |
| Temporal — Activity Definition | https://docs.temporal.io/activity-definition | Timeouts, retries |
| Microsoft — Durable Task for AI Agents | https://learn.microsoft.com/en-us/azure/durable-task/sdks/durable-task-for-ai-agents | Checkpoints, HITL waits |
| LangGraph — Persistence | https://docs.langchain.com/oss/python/langgraph/persistence | Thread vs long-term memory |
| LangGraph — Durable Execution | https://docs.langchain.com/oss/python/langgraph/durable-execution | Resume without replay waste |
| LangGraph — Interrupts | https://docs.langchain.com/oss/python/langgraph/interrupts | HITL pause/resume |

## Observability

| Source | URL | Use for |
|--------|-----|---------|
| OTel GenAI Observability (2026) | https://opentelemetry.io/blog/2026/genai-observability | Spans, tokens, content capture defaults |
| OTel AI Agent Observability (2025) | https://opentelemetry.io/blog/2025/ai-agent-observability | Agent conventions direction |
| OTel GenAI Semantic Conventions | https://github.com/open-telemetry/semantic-conventions-genai | Attribute registry |

## Optional platform runtimes (ADR options only)

| Source | URL | Note |
|--------|-----|------|
| AWS Bedrock AgentCore | https://aws.amazon.com/bedrock/agentcore/ | Managed runtime option |
| Google ADK | https://adk.dev/ | Hybrid graph option |
| OpenAI Agents SDK | https://openai.github.io/openai-agents-python/ | SDK harness option |

## Kit-local

| Source | Path | Use for |
|--------|------|---------|
| Master reference | `AI_Agent_Engineering_Master_Reference.md` | Learning modules / philosophy |
| Coding skill | `skill/production-ai-agent-engineering/` | Agent build process |
