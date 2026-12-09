# Stopping audit-dashboard from publishing a payload its own gate rejected — 2026-12-09 (wakeup 96)

## The chain, end to end
`48239164655`: 98.2-min job → commit step fails on payload integrity → **deploy runs 47.53 min anyway**.

The refusal was already precise at the bottom of the stack; two layers threw the information away:

| layer | before | after |
|---|---|---|
| `tools/apply_dsr_probation_labels.py` | exits **3** with `REFUSING: '<strategy>' appears twice with different metrics` | unchanged — the verdict already existed |
| `.github/scripts/audit_dashboard_post_merge.sh` | `python3 … --apply \|\| exit 1` — collapsed 3 into a generic failure | `\|\| exit $?` — propagates **6c902d362c71** |
| `.github/scripts/push_with_cadence_backoff.sh` | `if ! bash "$POST_MERGE_HOOK" …; then … exit 1` | captures the hook's code and `exit "$_hook_rc"` — **13ef7d734d54** |
| `.github/workflows/audit-dashboard.yml` | deploy `if: always() && steps.recording_stamps.outcome != 'failure'` | sets `PUBLISH_REFUSED=1` when the push exits 3; deploy adds `env.PUBLISH_REFUSED != '1'` — **f957ce5af884** |

`bash -n` clean on both shell scripts; `yaml.safe_load` clean on the workflow.

## What is deliberately preserved
The `always()` on the deploy step is **not** removed. Its 2026-04-27 rationale — a push-lock or auth failure must not leave `/audit` stale behind a green URL badge — still holds and still applies to every failure mode except this one. Only a **verification refusal** (the gate saying the payload is unverified) now blocks publication. Fail-open on the flag: if `PUBLISH_REFUSED` is never written, the deploy behaves exactly as before.

## Why three files for one behaviour
Because the exit code is the only channel that survives the layers, and it was being rewritten at each hop. Each edit is the smallest one that keeps the code intact; none changes what a caller sees for a generic (non-3) failure.

## What the next runs must show
1. **`ci-tests`** on `f957ce5a` — `tests/test_push_with_cadence_backoff.py::test_post_merge_hook_runs_before_every_push` must stay green. The hook is still invoked once, before every push; only the exit code it produces is now honoured.
2. **The next `audit-dashboard` run** must deploy normally (no refusal → no flag → 47-min publish as before). If it hits the `claude_ml_moderate_mut` refusal again, the deploy step must show **skipped** with the `payload refused by post-merge gate` warning, and the run should finish ~47 min sooner.

## Not fixed, and not claimed
The duplicate itself — `claude_ml_moderate_mut` appearing twice with **different** metrics — is a data defect in `audit_dashboard/data/anti_overfit_audit.json`, upstream of everything here. The tool deliberately refuses to guess which copy is right ("two contradictory claims, and silently dropping one would rewrite what the payload says"). Until someone decides which row is authoritative, the hour that hits it will still refuse to publish — correctly, and now without spending 47 minutes publishing the refused payload.
