# A check that inspected key names and could never pass — 2026-12-09 (wakeup 122)

The second-largest annotation cluster in the estate (41 lines across 3 workflows) is
`missing proof-protocol keys: ['pf','sharpe','n','wr','oos_pf']`. Today I found out what it actually does.

## The fingerprint
`gainer_scores_latest.json` is a **dict**, not a list:

```json
{"generated_at": "...", "threshold": 0.55, "total_scanned": 50, "buy_signals": 9,
 "top": [20 picks], "all_scores": [50 rows]}
```

The step loads it and runs `for i, p in enumerate(picks)`, which yields the **six key names as strings**, so
`[k for k in required_keys if k not in p]` is a **substring test on the key name**. The archived log
(`48279213370_gainer-predictor.zip`) carries the evidence:

```
##[warning]Gainer pick 0 missing proof-protocol keys: ['pf', 'sharpe', 'wr', 'oos_pf']      <- no 'n'
##[warning]Gainer pick 1 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']  <- has 'n'
##[warning]Gainer pick 2 missing proof-protocol keys: ['pf', 'sharpe', 'wr', 'oos_pf']
##[warning]Gainer pick 3 missing proof-protocol keys: ['pf', 'sharpe', 'wr', 'oos_pf']
##[warning]Gainer pick 4 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
##[warning]Gainer pick 5 missing proof-protocol keys: ['pf', 'sharpe', 'n', 'wr', 'oos_pf']
```

`'n'` is reported **missing** exactly at indices 1, 4, 5 — which are exactly the keys without the letter n
(`threshold`, `top`, `all_scores`). Replaying the old logic against the file on main reproduces all six
warnings, in that order, character for character.

So the check inspected **zero picks**. It could not tell a complete pick from an incomplete one, and its
"candidates not money-ready" verdict was true only by accident.

## Landed `0b8386b0e7`
- iterate the real candidate list (`top` — the 20 scored picks), falling back to `picks`/`all_scores`;
- skip and count non-dict entries so a string can never be treated as a pick again (that is the whole bug class);
- state how many picks were inspected in the summary, so `no warnings` can no longer be mistaken for `checked and complete`.

Verified: `yaml.safe_load` parses the job, the heredoc compiles standalone after dedent, CRLF preserved
(101 pairs, no bare LF), and the old-vs-new replay against main matches the archived log exactly.

## What the fix exposes
The deficiency is real, and now measurable:

| source | picks | carry `pf`/`sharpe`/`n`/`wr`/`oos_pf` |
|---|---|---|
| `gainer-predictor` → `top` | 20 | **0** (they carry `composite`, `confidence`, `rsi7/14`, `rr_ratio`, `atr`, velocities) |
| `alpha-engine-daily-picks` → `latest_picks.json` (19-20 warnings, indices 0..18) | ~19 | **0** |
| `equities-agent` | — | its copy of the check is written correctly (`data.get('picks', [])`) |

A pick with `composite`/`confidence` but no `pf`, `sharpe`, `n`, `wr` or `oos_pf` **can be ranked but not
scored**: there is no sample size, no risk-adjusted return and no out-of-sample check attached to it. That is
the mechanical reason a pick can look ranked-and-confident and still be ungradable — and
`alpha-engine-daily-picks` deploys its picks to the live site from a step that runs after this "soft audit,
does not fail".

The honest statement is not "these workflows are broken". It is: **they emit candidates and no evidence, the
audit step says so, and nothing downstream is required to act on it.** That is a policy question for the
owner; what changed today is that the audit now measures the real number instead of counting the letters in
its own key names.

## Rule this adds
*A membership test against an untyped object is a type error that reads as a finding.* `k not in p` is correct
for a dict, a substring test for a str, and a membership test for a list — the same expression, three meanings.
When a check reports aggregate "all keys missing" on every item, suspect the object before the data.

## Validations pending
`e2e59c6995` (12:10Z tick), `1374a925f9`, `abcf363af2`, `4ca9d3e8c7`, and now `0b8386b0e7` (next
gainer-predictor run must print `Proof-protocol metadata incomplete on 20 checked picks (of 20)`).
