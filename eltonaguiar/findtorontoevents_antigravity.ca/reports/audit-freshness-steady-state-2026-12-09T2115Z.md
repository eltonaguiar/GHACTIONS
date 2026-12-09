# /audit freshness: 15 minutes now, and what the number actually means

**Measured 2026-12-09T21:15Z**, minutes after producer run `48396214860` (started 20:18:53Z) deployed.

## The measurement

| artefact | `generated_at` | age at 21:15Z |
|---|---|---|
| `/audit/data/dashboard_data.json` | **2026-12-09T21:00:35Z** | **15.2 min** |
| `/audit/data/money_ready_verdict.json` | 2026-12-09T20:58:54Z | 16.9 min |

The payload carries its own provenance: `repo_sha: fa905a17e97927a68a388181d8409638ae14a80d`, which is the data commit this
run made at step 54. The HTTP fetch (Range, cache-busted) returns **206** and the file is live on the site, so the deploy
landed — *while the run is still executing its remaining steps*. Files appear per-host as the parallel FTP pushes them.

## The correction: 3h45m was an anomaly, not the steady state

At 20:47Z the same file read `generated_at 17:02:37Z` (**224.6 min**). That was reported as "/audit is 3h45m stale". It
was true, and it was not representative:

- the cron is `10 */3 * * *` — one producer every **3 hours**;
- the payload is generated **~42 min into** the run (20:18:53 start → 21:00:35 payload);
- so between two deploys the age **rises from ~15 min to >3 h** by construction.

224.6 min exceeded the 3-hour interval, which is the part that was genuinely wrong: that cycle's 18:10 slot did not
start until **20:18:53Z**, 128 minutes late (measured earlier). Steady state is what was measured now.

**Correct statement:** `/audit` payload age oscillates between roughly **15 minutes** (just after a deploy) and **3–4 hours**
(just before the next), averaging ~2 h. A single reading is meaningless without the run it came from.

## The page now discloses it

A peer's change is in production: the audit page's own JS composes the freshness line as

```
'Data from ' + ageText + staleWarn + sourceBadge + freshBadge
```

so age, a stale warning and the source are computed client-side from the payload rather than asserted in prose. The
earlier defect - a page built to prevent unlabelled numbers showing an unlabelled number - is closed. Verified by fetching
the live HTML (1.46 MB) and reading the template, not by trusting a changelog.

## Why it matters for the harness

`/audit` is downstream of `audit-dashboard`, and `audit-dashboard` is the corpus's most expensive scheduled job. The page
being 15 minutes fresh after a 56-minute run does not mean the pipeline is fast: it means the payload was generated
42 minutes ago and the deploy took another 15. **Freshness is set by the cron interval, not by the job's speed** — which is
the argument for splitting the generator from the deploy, not for making the generator faster.
