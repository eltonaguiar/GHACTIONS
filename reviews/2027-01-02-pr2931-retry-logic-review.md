# PR #2931 review - REQUEST CHANGES

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: #2931 "fix: improve retry logic for Spike Scanner and Meme Coin Scanner" (author eltonaguiar, not draft)
- Diff at review: 2 files, +9 / -5 (`.github/workflows/spike-scanner.yml` +1/-1, `tools/gh_curl_json.sh` +8/-4)
- Reviewed: 2027-01-02 05:20 EST (PR opened 2027-01-02 05:16 EST)
- Checks at review: conflict-marker-scan, scan-new-additions, guard, schedule-guards, Gitleaks PR diff scan, actionlint, lint-masking = SUCCESS; `test (3.12, shard 1/3)`, `shard 2/3`, `shard 3/3` still queued; mergeable UNKNOWN.

## Decision: REQUEST CHANGES (do not merge as-is)

### Finding 1 (blocking): the positional attempts argument is silently dropped

`tools/gh_curl_json.sh`:

```
-ATTEMPTS="${2:-4}"
+ATTEMPTS="${GH_CURL_ATTEMPTS:-8}"
```

The usage line still advertises `usage: $0 <url> [attempts]`, but `$2` is now ignored. Measured
callers that pass `4` positionally (git grep on origin/main):

| Caller | Line |
|---|---|
| `.github/workflows/crypto-winner-scan.yml` | 51 |
| `.github/workflows/meme-scanner-v2.yml` | 144 |
| `.github/workflows/spike-scanner.yml` | 54 |

They asked for 4 attempts and now silently get 8.

### Finding 1b: worst-case runtime grows ~10x for those callers

Backoff default also changes 20 -> 30 s, and jitter changes from `RANDOM % (attempt*5+1)` to
`RANDOM % calc_backoff + 1` (average = calc_backoff/2).

- Before (4 attempts, 20 s): waits 20+40+60 = 120 s + tiny jitter -> worst case ~150 s.
- After (8 attempts, 30 s): waits 30+60+90+120+150+180+210 = 840 s + jitter up to 840 s -> worst case ~1,680 s (28 min).

A scheduled scanner job can now sit ~28 min in retries against a dead host, which is the
opposite of the stated goal (recover faster from transient GoDaddy refusals).

Suggested fix:

```
ATTEMPTS="${2:-${GH_CURL_ATTEMPTS:-8}}"
```

(keeps env override, honours callers) and consider capping total sleep instead of raising
both attempts and backoff.

### Finding 2 (non-blocking): `fetch-depth: 0` for a one-file sparse checkout

`.github/workflows/spike-scanner.yml`:

```
-          fetch-depth: 1
+          fetch-depth: 0
```

This is a sparse checkout of `tools/gh_curl_json.sh` only; that file exists at the tip, so full
history is not needed and makes the job pay for the whole repo history (see #2900 large-file
analysis). Keep `fetch-depth: 1` unless a concrete failure is documented.

## What was verified

- Diff read from `gh pr diff 2931` (not a summary).
- Caller list from `git grep -n gh_curl_json FETCH_HEAD` on freshly fetched origin/main.
- Backoff arithmetic from the two script versions in the diff.

## CI evidence (added 2027-01-02 05:53 EST) - the finding is now proven by CI

- Run 53283428473 at head `e2de7a94ad1febbcddd308e5c3975d2f15a5165d`, `test (3.12, shard 2/3)` (job 165011164555):
  `5 failed, 3346 passed, 16 skipped, 22 deselected, 1 xpassed, 25 warnings in 211.28s (0:03:31)`.
- All 5 failures are in `tests/test_gh_curl_refusal_retry.py`, which drives the real script with the positional `attempts=3`:
  - `FAILED tests/test_gh_curl_refusal_retry.py::test_412_then_200_retries_and_returns_the_answer - AssertionError: assert 2 == 0`
  - `FAILED tests/test_gh_curl_refusal_retry.py::test_500_crash_page_then_200_retries - AssertionError: assert 2 == 0`
  - `FAILED tests/test_gh_curl_refusal_retry.py::test_a_burst_of_412_until_the_last_attempt_gives_up_as_a_host_refusal - assert 1 == 3`
  - `FAILED tests/test_gh_curl_refusal_retry.py::test_a_200_with_an_html_body_is_retried - AssertionError: assert 2 == 0`
  - `FAILED tests/test_gh_curl_refusal_retry.py::test_a_transport_failure_then_200_retries - AssertionError: assert 2 == 0`
- Runtime log line: `gh_curl_json: gave up after 8 attempts (last: HTTP 412, rc=0) - the host refused, this is not a verdict on the API key`.
- Main-side control: ci-tests is green on main (runs 53271565914 @ 2027-01-02 03:21 EST, 53268575799 @ 02:51 EST), so the red is the PR's, not main's.
- `coverage ratchet (gating)` (job 165014043480) is collateral, not a second defect: `##[error]a test shard did not pass (failure); no coverage verdict is possible` - its step short-circuits on `needs.test.result != success`.
- Posted on the PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2931#issuecomment-8305192101
  (a `--request-changes` review is rejected with `Can not request changes on your own pull request` - the token is the owner's).

## Not done

- No merge, no branch touched.
- Did not run shard 2 locally; the CI run is the evidence.
