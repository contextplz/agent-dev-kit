# Checklist: Reliability

- [ ] Timeouts on all external calls
- [ ] Retries only for retryable errors with backoff
- [ ] Idempotency keys for side effects
- [ ] Circuit breakers / fallbacks for critical deps
- [ ] Crash recovery via checkpoints
- [ ] Duplicate request dedupe (run idempotency)
- [ ] Cancellation behavior defined
- [ ] Stuck-loop detection
- [ ] Graceful degradation modes documented
- [ ] Load / soak basic test performed

Owner: TODO(AGENT)
