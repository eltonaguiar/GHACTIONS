# 2026-12-10T08:50Z — `queue: single` replaced my deploy, and the genome third attempt could never run

## The deploy I was waiting for was cancelled, not slow

`/audit`'s payload fix (#1935) needs one dashboard regen to reach the live site. I dispatched `48500562124` at 08:00Z. By
08:26Z it was **cancelled** and a scheduled run (`48504566889`, sha `2f9a80e2`) held the queue instead.

`audit-dashboard.yml` carries:

```yaml
concurrency:
  # 2026-12-08: cancel-in-progress=false protects only the RUNNING run. The
  # PENDING slot is governed by `queue`, whose default is `single`
```

So exactly one run may be pending, and a newer arrival replaces it. `cancel-in-progress: false` protects the run that is
executing (`48495973009`, 07:28, sha `f859a9b4`) but says nothing about my queued dispatch.

**The replacement is actually fine for the fix**: `2f9a80e2` is a later commit and I verified it carries the loader
(`function loadAuditDashboardData` present, `dashboard_data.json?' + Date.now()` absent). The run in flight (`f859a9b4`)
does not, so its deploy will ship the old page - the fix lands with the run after it.

Remaining `cache: 'no-store'` fetches in the template are for small sidecar JSONs (`denominator.json`,
`validation_gate_by_class.json`, `ueps_picks.json`, `hyro_quan_bridge.json`, `crypto_rsi5070_us_forward_status.json`), not
the 28 MB payload.

## `genome-daily-pipeline`: the third attempt was unreachable

Six consecutive 530 failures. Run `48499756358` shows the ladder is broken:

| step | result |
|---|---|
| `tdot_try1` (`continue-on-error: true`) | `conclusion: success`, **`outcome` failure** - which fired the pause |
| Pause before retrying | ran |
| `tdot_try2` | **failure** |
| Pause before the third attempt | **skipped** |
| Deploy (third attempt) | **skipped** |

Both third-attempt steps read `if: steps.tdot_try2.outcome == 'failure'`. The condition was true and the steps still did
not execute, because once `tdot_try2` failed the job state is failure and a step whose `if:` names no status function does
not run after a failed predecessor. The run is the evidence, not a doc reading.

Fixed in **#1943**: `if: failure() && steps.tdot_try2.outcome == 'failure'`, and both pauses are now `sleep 300` because two
530s one minute apart prove the lockout is longer than a minute.

It does not clear the 530 - that is host-side, as the previous cycle recorded (`ops-ftp-docroot-probe` 530s against
`162.210.101.60`, while `mirror-site` uploaded to tdotevent.ca over lftp+TLS at 06:44 and yesterday's matrix probe logged
all four credential sets in). **Verification pending:** dispatch `48505504322` is queued; the next run is either green on
attempt 2/3 or shows three attempts for the first time.
