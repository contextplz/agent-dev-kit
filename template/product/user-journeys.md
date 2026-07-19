# User Journeys

Document the main paths humans and systems take through the agent.

## Journey 1 — Happy path

**Name:** TODO(AGENT)

**Actor:** TODO(AGENT)

**Trigger:** TODO(AGENT)

**Steps:**

1. User submits goal
2. System authenticates / authorizes
3. Context assembled
4. Plan / workflow starts
5. Tools execute (with approvals if needed)
6. Verifier checks outcome
7. Response returned; audit recorded

**Success criteria:** TODO(AGENT)

**Failure / escalate:** TODO(AGENT)

## Journey 2 — Approval required

**Trigger:** T1/T2 tool proposed

**Steps:**

1. Agent proposes action with canonical args
2. UI/API shows grounded diff (not model prose alone)
3. Approver allow / edit / deny
4. On allow: execute with approval id bound to arg hash
5. On deny: safe stop or replan

## Journey 3 — Failure and recovery

**Trigger:** Tool error, timeout, or validation failure

**Steps:**

1. Classify error (retryable vs terminal)
2. Retry with backoff + idempotency key if safe
3. Else fallback model/path or escalate to human
4. Persist state; do not lose approval or partial progress

## Journey 4 — Kill switch / revoke

**Trigger:** Abuse, leak, runaway cost

**Steps:**

1. Disable agent or tool class
2. Revoke credentials / invalidate sessions
3. Quarantine memory writes if applicable
4. Preserve traces for forensics
5. Post-incident re-eval before re-enable

## Out of scope journeys

- TODO(AGENT)
