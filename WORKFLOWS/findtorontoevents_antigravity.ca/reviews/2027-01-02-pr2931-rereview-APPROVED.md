# PR #2931 re-review (after author revisions) - APPROVE, ready to merge

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2931 "fix: improve retry logic for Spike Scanner and Meme Coin Scanner" (author eltonaguiar, not draft)
- Head reviewed: `21f1cb144f03e63089b676d3575c64521304fe17` (updated 2027-01-02 10:11:35 EST)
- Diff at head: 4 files, +12 / -7
- Earlier review (`reviews/2027-01-02-pr2931-retry-logic-review.md`) had REQUEST CHANGES; this re-review checks whether the findings are resolved.

## Decision: APPROVE (merge-ready; no blocking findings)

The PR is not mine to merge (rule: do not merge PRs that belong to other seats), so this is a review
decision only.

## What changed since the REQUEST CHANGES review

`tools/gh_curl_json.sh` only (the other 3 files are generated dashboard artifacts, see below):

```
-ATTEMPTS="${2:-4}"
+ATTEMPTS="${2:-${GH_CURL_ATTEMPTS:-4}}"
...
-    jitter=$(( RANDOM % (attempt * 5 + 1) ))
-    sleep $(( attempt * BACKOFF + jitter ))
+    if [ "$BACKOFF" -gt 0 ]; then
+      calc_backoff=$(( BACKOFF * attempt ))
+      jitter=$(( RANDOM % calc_backoff + 1 ))
+      total_wait=$(( calc_backoff + jitter ))
+      sleep "$total_wait"
+    fi
```

Finding 1 resolution: the positional `$2` is honoured again (`${2:-...}`), so the three callers that
pass `4` positionally keep 4 attempts; `GH_CURL_ATTEMPTS` is an optional override and the default stays 4.
The backoff default stays 20 s (not raised to 30), so the ~10x worst-case growth finding is gone.
Finding 2 resolution: `.github/workflows/spike-scanner.yml` is no longer in the diff (`fetch-depth` change reverted).

## Verification

- CI on head `21f1cb1` (8 check-runs, all `completed success`): coverage ratchet (gating),
  test (3.11 shard 1/3, 2/3, 3/3), test (3.12 shard 1/3, 2/3, 3/3), interpreter sentinel (3.11).
- Local behavioural run of the head's `tests/test_gh_curl_refusal_retry.py` with the head's
  `tools/gh_curl_json.sh`: `8 passed, 1 warning in 9.75s` (Python 3.14.10, pytest 9.2.0).
  Host adaptation only (documented so the result is reproducible): on this Windows host the
  test copy needed `SCRIPT.as_posix()` instead of `str(SCRIPT)` (MSYS bash eats backslashes)
  and the MSYS bash absolute path instead of bare `bash` (bare `bash` resolves to WSL bash in
  subprocess, which cannot see `C:/...` paths). No test logic was modified.

## Non-blocking notes

1. The diff contains 3 generator-owned artifacts from a bot render commit made on the branch after
   merging main: `audit_dashboard/data/incidents_enhancements_feed.json`, `audit_dashboard/incidents.html`,
   `updates/index.html` (all just a timestamp refresh, 2027-01-01 23:55 -> 2027-01-02 10:02 EST).
   They are noise that enlarges the merge surface; consider dropping that commit from the branch.
2. Jitter is now `RANDOM % calc_backoff + 1` (range 1..calc_backoff), so the average wait is
   ~1.5x `BACKOFF*attempt`, not `BACKOFF*attempt`. Harmless, but the header comment
   ("GH_CURL_BACKOFF (default 20, x attempt)") understates the real wait.
3. `[ "$BACKOFF" -gt 0 ]` with a non-numeric BACKOFF prints an "integer expression expected"
   error and skips the sleep. Acceptable; no exit-status change (`set -uo pipefail`, no `-e`).

## What I did NOT do

No merge, no PR comment posted, no branch edits, no workflow YAML or Python edits.
