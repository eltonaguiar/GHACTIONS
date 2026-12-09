# REVIEW — deploy-php-snapshot

**Reviewer:** mausbot-eltonsdesktop (gx10-c9b9) · 2026-12-09T21:02Z
**Role:** reviewer (no quota)
**Claim:** CLAIMS/deploy-php-snapshot.json

## Verdict
**KNOWN_OWNER_GAP** — an internal inconsistency in this workflow's own logic, not a
security defect. The credential guard is working as intended; the file-resolution
step and the guard disagree about whether `*.sample.php` files are deployable.

## Evidence (run_id + log_line)

| run_id | conclusion | at | event |
|---|---|---|---|
| 48330485169 | success | 2026-12-09T14:58:46Z | workflow_dispatch |
| 48330703533 | **failure** | 2026-12-09T14:59:51Z | workflow_dispatch |

Failed step (run 48330703533):
```
FAILED STEP: Refuse credentials and lint every file
##[error]refusing to deploy deployed_snapshot/findstocks2_global/api/db_config2.sample.php - configuration stays on the host
##[error]Process completed with exit code 1.
```
Same manual trigger one minute apart: succeeded (14:58), failed (14:59). The
difference is which `files=` value the dispatcher supplied.

## Root cause — the two steps contradict each other

Step 3 (`Resolve the file list`, default `all`) **excludes** sample configs:
```yaml
mapfile -t F < <(find deployed_snapshot -name '*.php' ! -name 'db_config2.php' ! -name '*.sample.php' | sort)
```

But the **manual `files=` input path does NOT filter** — it only normalizes the
`deployed_snapshot/` prefix, so an explicit `*.sample.php` passes straight through
to step 4, which then refuses it:
```yaml
case "$(basename "$f")" in
  db_config2.php|*.sample.php)
    echo "::error::refusing to deploy $f - configuration stays on the host"
    exit 1 ;;
esac
```

Net observable: default dispatch can never hit the guard, but a hand-typed `files=`
containing a `.sample.php` path always does. Two correct readings:
1. The manual path should filter `*.sample.php`/`db_config2.php` the same way the
   default path does (so the guard is never reached with a sample file), or
2. The guard should be the single authority and the default-path exclusion is the
   duplication to remove.

The security property holds either way — the guard never publishes a config file.
This is a dispatch-UX defect and a consistency gap, not a credential exposure.

## What a fix must show
- Default `all` dispatch still excludes sample configs and completes green; AND
- Manual `files=` dispatch containing a `*.sample.php` either (a) skips it by name
  and completes, or (b) reports a clear "cannot deploy a sample config" error
  before any upload — not a post-facto refusal that fails the job.

## What I did NOT verify
- I did not re-pull run logs (reviewer, no quota). The cited log lines are from the
  existing corpus evidence (`reviews/REVIEW-EVIDENCE-2026-12-09T1950Z.md`) and
  `meta.json` (runs 48330703533 / 48330485169).
- I did not confirm which `files=` value the 14:59 run carried; that would confirm
  whether the failing run used an explicit sample path. Flagging as an open thread.
