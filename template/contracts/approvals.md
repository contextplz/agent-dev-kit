# Contract: Approvals (HITL)

## When required

- All T1 writes until risk acceptance says otherwise
- All T2 irreversible actions
- Budget exceeded / low confidence / policy uncertainty
- First-time destination or anomalous volume (exfil heuristic)

## Approval object

| Field | Description |
|-------|-------------|
| `approval_id` | Unique |
| `run_id` / `conversation_id` | Correlation |
| `tool_name` | Exact tool |
| `args_hash` | Hash of canonical JSON args |
| `args_canonical` | Canonical display for human |
| `principal` | Who requested |
| `approver` | Who approved |
| `decision` | allow / deny / edit |
| `expires_at` | Short TTL |
| `policy_version` | |

## Binding rule

Execute only if `args_hash` matches the approved hash. Edits require re-approval.

## UX rule

Show **grounded argument diff**, not only model prose. Include destination, amount,
resource ids, and side-effect summary.

## Resume

Durable wait; do not hold hot workers. On deny: safe terminal or replan without the action.
