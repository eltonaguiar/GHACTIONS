# 2026-12-10T11:15Z — three provisional rows promoted, and the index builder was writing to the wrong root

## The promotions needed a review file, not a note

I set `verdict: GREEN_VERIFIED` + a cited run id in three `meta.json` files. `INDEX.json` did not move. The reason is in
`tools/build_index.py`:

```python
def _honest_verdict(repo, meta):
    """A green run is not a review: without a review file the label is provisional."""
    if meta.get("verdict") != "GREEN_VERIFIED": return meta.get("verdict")
    d = repo / "WORKFLOWS" / meta["slug"]
    has = list((d / "latest").glob("REVIEW.md")) or list((d / "reviews").glob("*.md"))
    return "GREEN_VERIFIED" if has else "PROVISIONAL_GREEN"
```

The corpus refuses a green label that is not backed by a review document. That is the rule working as designed, and my
first attempt was simply a note - so the index downgraded it. `zero-job-run-guard` had a decisive log line and no review
file at all; `crypto-intraday-sim` and `deploy-php-snapshot` already had reviews, which is why they promote once the index
is actually rebuilt.

## Promoted (3 of 8)

| workflow | run | the line that decides it |
|---|---|---|
| `crypto-intraday-sim` | `48527954621` | `"resolved": 30,` / `"unresolved": 0,` - the bridge re-resolved 30 ticks intrabar-honestly from real bars |
| `deploy-php-snapshot` | `48416044579` | `deployed_snapshot/live-monitor/api/daily_picks.php` (+ two siblings) |
| `zero-job-run-guard` | `48525970428` | `Artifact zero-job-runs has been successfully uploaded! Final size is 203 bytes. Artifact ID is 16394981400.` - new review document written at `WORKFLOWS/zero-job-run-guard/reviews/REVIEW-EVIDENCE-2026-12-10-hermes.md` |

Result: `GREEN_VERIFIED 400 -> 403`, `PROVISIONAL_GREEN 8 -> 5`.

## Still provisional (5), with the reason on the record

| workflow | why |
|---|---|
| `torontoevent-deploy-riseoftheclaw` | only `[FORWARD GATE] 0/1 picks from validated algos` - a gate, not a deploy |
| `ml-battleground-retrain` | `hub-vintage-guard: OK`, `source-reversion-guard: OK` - guards, not a retrain outcome |
| `fix-survival` | no line matching saved/wrote/committed/uploaded |
| `battle_test` | latest completed run is `27452766767` from 2026-12-06 |
| `rapid-validation-CLAUDECODE_Feb152026` | prints `=== Checking Deployed Status ===` and no result |

## The trap found on the way

`python tools/build_index.py --repo .` from the corpus root reported success and wrote **nothing to the real index** - it
globbed `./WORKFLOWS/*/meta.json`, found none, and wrote an empty `INDEX.json` / `INDEX.md` at the corpus root. The real
index under `eltonaguiar/<repo>/` was untouched, so `git status` looked clean for it and the promotions silently did not
publish. Two stray root files were the only evidence.

`build_index.py` now refuses:

```
$ python3 tools/build_index.py --repo .
. has no WORKFLOWS/ directory - pass --repo <owner>/<repo> as stored in the corpus, not the corpus root
  (a root build writes an empty INDEX.json beside the real one)
rc=1
```

and the correct invocation still rebuilds 460 rows. Verified both directions.
