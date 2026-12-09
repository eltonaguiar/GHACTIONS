# Review Stub — meme-scanner.yml (CONDITION)

**Workflow:** `meme-scanner.yml` — "Meme Coin Scanner Auto Scan & Resolve"
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca
**Review date:** 2026-12-09
**Severity class:** CONDITION (lower-run/lower-cost)
**Flagged signature:** `timeout:14` (of ~160 window runs)
**Classification:** RECOVERED

## Evidence

- **Recent runs (schedule):** last 10 schedule runs all `success` (e.g. run 48269339293, 48260034925, 48243766650, 48227485530, 48219912483, 48212000093; latest 2026-12-09T09:19Z). No current failures.
- **Failing schedule runs in last ~400:** 2 — run 47503098372 (2026-12-05T09:13Z) and 47498179177 (2026-12-05T08:15Z). Both are on 2026-12-05 only.

## Log signature (run 47503098372, job `meme-scan`)

```
##[error]fatal: could not read Username for 'https://github.com': terminal prompts disabled
The process '/usr/bin/git' failed with exit code 128
```

This is a **git push credential failure** in the `Commit meme scanner JSON export` state (`git pull --rebase` → `bash .github/scripts/safe_push.sh`), not a run timeout. Reproduced in the second Dec-5 run. No `timeout-minutes` limit was hit (the 5‑min job timeout was not the failure driver).

## YAML configuration

- **Triggers:** schedule `4 */2 * * *` (scan) + `4 */3 * * *` (resolve); `workflow_dispatch`.
- **Concurrency:** group `meme-scanner-${{ github.ref }}`, `cancel-in-progress: false`.
- **Permissions:** `contents: write`.
- **Job timeout:** `timeout-minutes: 5`.
- **Continue-on-error:** `true` on all scan/resolve/snapshot/stats/export/commit steps.
- **Retries:** none (git push via `safe_push.sh`).

## Assessment

- **Signature real?** The `timeout` label is a **misattribution** — the actual failure evidence is a transient **git push authentication error** on 2026-12-05 (credential/`GH_PAT` blip), present in 2 consecutive runs that day and absent since.
- **Current state:** green; 0 failures in recent window. No recurrence.
- **Disposition:** keep (schedule). No action required. If these git-push auth errors recur, harden the commit step with a retry/`GH_PAT` fallback and verify `safe_push.sh` honors the token.
