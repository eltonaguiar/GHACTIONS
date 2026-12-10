# The secret I replaced the admin key *with* does not exist

**Verified 2026-12-10T15:32:28Z** from a log where both kinds of secret appear side by side.

## The evidence

`daily_runs.yml` already uses the correct reference — `SM_ADMIN_KEY: ${{ secrets.SM_ADMIN_KEY }}` — and its run log shows:

```
SM_ADMIN_KEY: 
ERROR: POST ingest_regime failed: Invalid URL '/regime.php?action=ingest_regime&key=': No scheme supplied.
ERROR: GET algo_stats failed: Invalid URL '/regime.php?action=algo_stats&key=': No scheme supplied.
```

In the **same** log, genuinely-set secrets render masked:

```
AUDIT_DB_PASS: ***
DB_PASSWORDS_JSON: ***
```

So `SM_ADMIN_KEY` is **empty, not masked** — and the URL shows the same fact from the other side: `key=` with nothing after it.
Two independent renderings, one conclusion.

## What that means for the two PRs

| PR | state | consequence |
|---|---|---|
| **#2064** | **merged** | `worldclass-pipeline.yml` (14 sites), `worldclass-intelligence.yml` (10), `regime-detector.yml` (3) now reference an **empty** key. Their admin calls fail; the pipeline still completes because those steps are optional/warned, so the degradation is quiet. |
| **#2071** | open | would convert 48 **working** literals into `key=` across 10 workflows. **Blocked** — commented on the PR with the order of operations. |

The uncomfortable part: **the literals were the only reason those admin calls worked.** Removing a credential from a public repo is
right, but doing it before the replacement secret exists trades a security improvement that is *already incomplete* (the value is
in public history) for a functional regression that is not.

## Order of operations

1. Set `SM_ADMIN_KEY` in repository secrets to a **rotated** value — reusing the exposed one defeats the exercise.
2. Then merge #2071; `key=$SM_ADMIN_KEY` resolves and the calls keep working.
3. `MEME_SCAN_KEY` if the meme scanner needs a distinct value; otherwise the `|| secrets.SM_ADMIN_KEY` fallback covers it.

Not a revert: reverting #2064 would put a live credential back into the tree, which is worse than a degraded enrichment.

## Rule

**A "replace the literal with a secret reference" change has a precondition: the secret exists.** Before merging one, find a log
line where that secret is already referenced and check how it renders — `***` means set, an empty value means unset. That is one
log read, and it is the difference between a security fix and an outage. I merged #2064 without doing it; the check I should have
run took one call.

## Not yet validated

Run `48568899420` was still in step `13` at this timestamp (started 15:12:44). It remains the first run that exercises **#2070's**
`timestamp_utc` query together with **#2062**'s guard, and nothing here claims otherwise.
