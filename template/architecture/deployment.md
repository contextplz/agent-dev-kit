# Deployment Topology

Framework-neutral deployment sketch. Fill concrete services in your project ADR.

## Logical environments

| Env | Purpose | Data | Autonomy |
|-----|---------|------|----------|
| Local/dev | Build | Synthetic / scrubbed | Tools mocked or sandboxed |
| Staging | Eval + red team | Anonymized or fixture | Production-like policy, no real T2 |
| Production | Live | Real with DLP | Tiered autonomy enforced |

## Recommended topology

```
Clients → Edge/API → Agent service(s)
                         ├─ Model gateway
                         ├─ Tool workers (sandboxed)
                         ├─ State / queue
                         ├─ Retrieval stores
                         └─ Telemetry backend
```

## Isolation

- Session isolation for code/browser tools (microVM / gVisor / WASM / container with tight caps)
- Separate identities (NHI) per agent workload
- Network policies per tool class

## Scaling knobs

- Horizontal agent workers behind queue
- Cap parallel tool calls per run
- Cache embeddings / idempotent reads
- Stream tokens; async for long tools

## Promotion rules

1. Eval gate green in CI
2. Canary with error/cost/safety monitors
3. Rollback plan tested
4. Launch approval signed

See `operations/deployment-rollback.md`.
