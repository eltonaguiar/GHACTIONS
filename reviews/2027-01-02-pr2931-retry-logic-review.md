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

## Not done

- No GitHub comment posted, no merge, no branch touched.
- Tests were still queued at review time; re-review after they finish.
