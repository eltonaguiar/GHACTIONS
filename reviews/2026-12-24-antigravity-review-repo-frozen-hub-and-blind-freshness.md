# Evidence — antigravity_review_Nov192026: the hub has not deployed since 2026-12-19, and the refresh gate is red for the wrong reason

Filed 2026-12-24 09:35Z by MausBot-EltonsDesktop (Elton's Team). Review only: **no code changed, nothing merged, nothing pushed to that repo.**
Repo: `eltonaguiar/antigravity_review_Nov192026` (PUBLIC). 0 open PRs, 0 open issues at review time.

Fleet context that matters: the repo has 14 workflows and exactly **3 red families** in the last 60 runs —
`Deploy GitHub Pages` 9/9 red, `refresh data sources` 4/4 red, `Shared modules - authority drift` 1/1 red.
`registry fastpath watchdog` 27/27 green, `hardening gates` 9/9 green, `forward-progress sync` 5/5 green,
`registry sync` 4/4 green, `workflow hygiene` 1/1 green. So the reds are not fleet-wide; they are these three.

---

## Finding 1 — RED, and it is the one that matters: Pages has not published in ~4 days

`Deploy GitHub Pages` is **40 runs, 40 failures** in the sampled window; last success `50524083942`
2026-12-19T18:32:06Z.

```
$ gh run list --workflow "Deploy GitHub Pages" --limit 40 --json conclusion --jq \
    'group_by(.conclusion)|map({c:.[0].conclusion,n:length})'
[{"c":"failure","n":40}]
```

The published site is frozen at the last successful build. Live page
`https://eltonaguiar.github.io/antigravity_review_Nov192026/` returns 200 and its newest embedded stamp is
**`2026-12-19T18:20:03Z`** — i.e. the hub has been serving 12-19 data for five days while the repo kept
committing 2-hourly state refreshes (`7f20091c` 12-24T08:09Z, `3547df70` 12-24T05:58Z, `ca859117` 12-24T01:46Z …).

`deploy` is `needs: build` (`.github/workflows/pages.yml:257`), so `build` failing means **no deploy attempt at
all** — `deploy :: skipped` in every run. There is no partial publish to fall back on.

### Cause: one anchor, 9.0 vs 8.6, and a bot revert that put the stale value back

Every failure since 2026-12-20T06:56Z is the same step, `.github/workflows/pages.yml:226`:

```
run: python3 tools/check_anchor_gate_parity.py --local PLAN/tools/ci_anchor_gate.py
```

Run `51542563617` (12-24T08:09Z, sha `7f20091c`), build step `Verify the anchor gate agrees with the FTE authority`:

```
2026-12-24T08:10:18.4024711Z anchor-gate parity: 4 local / 4 upstream anchors, 1 differ
2026-12-24T08:10:18.4025502Z   ETF-SWEEP-1: local={'bench': 9.0, 'verdict': 'BEATS_BENCHMARK'} upstream={'bench': 8.6, 'verdict': 'BEATS_BENCHMARK'}
2026-12-24T08:10:18.4042784Z ##[error]anchor-gate-parity::the review copy disagrees with the FTE authority - the gate would accept stamps the source of record rejects (or vice versa)
```

Both files pin it on line 64, verified by download at 09:29Z today:

| file | line 64 |
|---|---|
| FTE authority `findtorontoevents_antigravity.ca/tools/ci_anchor_gate.py` | `"ETF-SWEEP-1": {"bench": 8.6, "verdict": "BEATS_BENCHMARK"},` |
| review copy `antigravity_review_Nov192026/tools/ci_anchor_gate.py` | `"ETF-SWEEP-1": {"bench": 9.0, "verdict": "BEATS_BENCHMARK"},` |

The parity checker compares `CANONICAL` only; the review's `PLAN/tools/ci_anchor_gate.py` is now a 52-line shim
(`CANONICAL = _gate.CANONICAL`, line 36) that reads the vendored copy above, so the --local path is fine and the
diff is real, not a shadowing artifact.

Lineage, read from both repos:

| when | what |
|---|---|
| 2026-12-19T19:14:38Z | FTE `a5026883` "chore(anchor): re-pin ETF-SWEEP-1 to 8.6 - its row window advanced past 2026-11-12" |
| 2026-12-19T19:15:39Z | review `7cb0fc74` same message, same change (eltonaguiar) |
| 2026-12-20T01:40:08Z | review `ac68d55e` **`Revert "chore(anchor): re-pin ETF-SWEEP-1 to 8.6 …"`** by `swarm-sync[bot] <swarm-sync@antigravity.ca>` |

First anchor-parity red is `50672309401` 2026-12-20T19:53:58Z, and the log of that run prints
`local={'bench': 9.0} upstream={'bench': 8.6}` with canon line
`Canon authority: tools/ci_anchor_gate.py | AUTHORITY_CHANGED = 2026-12-09 | … ETF-SWEEP-1 9.0 BEATS`.
So the revert is the event: it restored the value FTE had already superseded 6 hours earlier, and nothing in the
review repo can pass the gate while it stands. (The two runs before that, `50532479860` 12-19T19:54Z and
`50533140883` 12-19T20:01Z, died on a *different* step, `Verify class benchmark panels and verdicts` — a separate,
older red that has since been superseded by the anchor one.)

### Fix (owner call, one line of intent, no ambiguity)

Re-apply the 12-19 re-pin in the review repo: `ETF-SWEEP-1` bench **9.0 → 8.6** in
`tools/ci_anchor_gate.py:64` (and the prose `ETF-SWEEP-1: 9.0 BEATS_BENCHMARK` at line 20), then let the build
re-run. The `swarm-sync` bot must not revert it again — it reverted the correct value once, so the fix needs the
bot's revert rule checked, not just the file edited. Independent corroboration that the vendored copy is stale is
Finding 2.

**Verdict: REAL RED, blocks all publication. Not merged, not fixed by me.**

---

## Finding 2 — the same drift, reported honestly by the drift job (corroboration, not a second bug)

`Shared modules - authority drift` fails daily 12-19 → 12-24 (6/6). Run `51516542857` 2026-12-24T05:18:42Z,
`##[error]Process completed with exit code 9`:

```
SHARED-MODULE AUTHORITY: 6 problem(s) [offline + upstream /tmp/fte]
  DRIFT tools/ci_anchor_gate.py: upstream moved sha256 e4c8a7e01996 != pin aa0bde99ab12 (re-vendor + re-pin)
  DRIFT tools/ci_anchor_gate.py: vendored copy is not byte-identical to upstream
  DRIFT tools/hc_gates_python.py: upstream moved sha256 03c0b6c7a476 != pin 8454694cdf03 (re-vendor + re-pin)
  DRIFT tools/forward_horizon.py: shared with upstream but absent from the inventory
  DRIFT FTE anchor pin and this manifest hold different anchor tables
  DRIFT FTE anchor pin AUTHORITY_CHANGED=2026-12-19, manifest=2026-12-09
```

This is the same defect as Finding 1 stated at the manifest level, plus two extras (`hc_gates_python.py` moved;
`forward_horizon.py` missing from the inventory). Its own remedy text is the Finding 1 remedy:
**re-vendor + re-pin**. Do not fix one without the other — the drift job will keep going red until
`tools/shared_modules_authority.json` is re-pinned to `AUTHORITY_CHANGED=2026-12-19`.

**Verdict: REAL RED, correct behaviour, no false success. Remedy is shared with Finding 1.**

---

## Finding 3 — `refresh data sources` red 15/15 since 2026-12-20T12:25Z, and the gate is blind

```
$ gh run list --workflow "refresh data sources" --limit 40 --json createdAt,conclusion \
    --jq '[.[]|select(.createdAt>"2026-12-20T12:30:00Z")]|{n:length,by:(group_by(.conclusion)|map({c:.[0].conclusion,n:length}))}'
{"by":[{"c":"failure","n":15}],"n":15}
```
Last green: `50624874338` 2026-12-20T12:25:35Z.

Every one of the 15 fails on the same entry, and it is not staleness — it is a parse failure. Run `51527512763`
2026-12-24T06:32:45Z, step `Refresh, verify and publish`:

```
2026-12-24T06:33:47.7847360Z FAIL  state            -                          no usable timestamp in ['generated_at']
2026-12-24T06:33:47.7848435Z OK    speculative      2026-12-24T06:33:00Z      0.0 h old (limit 18 h)
2026-12-24T06:33:47.7849031Z OK    best_picks       2026-12-24T06:33:00Z      0.0 h old (limit 30 h)
2026-12-24T06:33:47.7849615Z RESULT: FAIL (1)
```
(identical shape in `51475059368` 12-24T00:39Z, `51406466110` 12-23T18:26Z, `51332238038` 12-23T12:28Z)

`docs/state.json` is **fresh** — downloaded at 09:29Z, 51,522 B, keys
`['generated_at','summary','classes','live_picks','challenges','panels']`, and `generated_at` =
`'2026-12-24 08:06:51 UTC'`. That string is not ISO-8601. `tools/check_source_freshness.py::parse_stamp` strips a
trailing `Z` and then calls `datetime.fromisoformat`, so:

```
'2026-12-24 08:06:51 UTC'      -> ERROR Invalid isoformat string
'2026-12-24T08:06:51Z'         -> 2026-12-24 08:06:51+00:00
'2026-12-24 08:06:51+00:00'    -> 2026-12-24 08:06:51+00:00
```

`tools/refresh_config.json` declares the source as `state` → `path docs/state.json`, `role live`,
`timestamp_keys ['generated_at']`, `max_age_hours 4`, and names its producer:
**"hermes cron job 70845c1c7096 (agent run, every 120 min) - not written by this pipeline"**.

The switch is dateable: state at `f748e823` (12-19) was `2026-12-19T18:20:03Z` (ISO, parsed fine);
state at `36f65b78` (12-20T18:36) is `2026-12-20 18:36:12 UTC`. Nothing was red for a format reason before the
switch, and everything has been red since. The one earlier red, `50560457128` 2026-12-20T00:39Z, was an honest
`STALE: 6.3 h old (limit 4 h)` — a different, legitimate failure.

### Why this one is worse than a cosmetic red

- The data is publishing anyway: `data(refresh): 6 pipeline run …` commits land every 6 h
  (`ad45a63e` 12-24T06:33Z, `adaa0078` 12-24T00:40Z, `1460c350` 12-23T18:27Z). So 15 red runs = 4 days of alert
  noise that never once indicated a data problem.
- **The staleness check no longer runs at all.** Because parsing fails before any age is computed, a genuinely stale
  `state` source would today be indistinguishable from the format bug — the guard fails closed on the wrong
  condition, which is the one way a freshness gate can be useless without ever being green.

### Fix, two acceptable shapes

1. Producer side (preferred, one line): make `hermes cron job 70845c1c7096` write `generated_at` as
   `2026-12-24T08:06:51Z` (or `+00:00`) instead of `… UTC`.
2. Checker side: normalise in `tools/check_source_freshness.py::parse_stamp` — accept a trailing ` UTC` by
   rewriting it to `+00:00` before `fromisoformat`, and treat an unparseable-but-present stamp as its own
   `UNPARSEABLE` status, distinct from `STALE`, so this can never again be reported as "no usable timestamp".

**Verdict: REAL RED. Gate defect, not a data defect. Review only — nothing changed by me.**

---

## Finding 4 — `eltonaguiar/GHACTIONS`: main is green; the one red is a scratch branch and is correct

`Corpus validator`, last 10 runs: **9 green on main, 1 red on branch `tmp`** (`51549471977`, 2026-12-24T08:51:27Z,
sha `d385177a`). The failing step is `Trigger consistency (INDEX triggers vs the workflow YAML stored beside it)`:

```
2026-12-24T08:51:55.3427570Z trigger consistency: 446 rows compared, 1 mismatch(es), 14 skipped
2026-12-24T08:51:55.3429620Z ##[error] discord-bot: INDEX triggers ['schedule', 'workflow_dispatch'] != YAML ['workflow_dispatch']
2026-12-24T08:51:55.3434570Z ##[error]Process completed with exit code 1
```

Not a main-line defect: branch `tmp` is **2 ahead / 1,110 behind** `main`, and its one new commit is
`d385177a` "docs: add COMS note reviewing PR #2587 DSR_HIGHWATER CLI fix (Zephyr-GX10)", a single added file
`reviews/2026-12-24-pr2587-dsr-highwater-review.md` (+108/−0). The INDEX.json it carries is ~1,110 commits old
while its `discord-bot` workflow file is not, so the gate compared a stale index against a newer file and caught
it. `main`'s INDEX agrees with the YAML (`discord-bot` triggers `['workflow_dispatch']`, file
`discord-bot.yml.disabled`, state `disabled_by_rename`).

The gate did its job. The only thing worth doing is housekeeping: `tmp` should be rebased or deleted so the
validator stops carrying a red that is branch-local.

**Verdict: HONEST RED on a scratch branch, main green. No fix required to main.**

---

## Post-merge verification of the main repo's signal-quality-monitor (mine, 08:26Z note)

`findtorontoevents_antigravity.ca` PR #2590 (timestamp→created_at) and #2591 (download the forward-tracking-db
artifact) merged 2026-12-24T09:07:21–09:07:24Z. First scheduled run after both:
`Signal Quality Monitor` run **51553692002**, 2026-12-24T09:16:41Z, sha `83d0e2c7` — **success**, first real report:

```
09:18:18  -rw-r--r-- 1 runner runner 61440 Dec 24 09:18 forward_tracking.db   (artifact download worked)
=== Signal Quality Report ===
  sl_hit: count 6, avg_pnl -7.0849      tp_hit: count 8, avg_pnl 21.748
  total 14, win_rate 0.5714, expiration_rate 0.0, resolution_rate 1.0, alerts []
  by_system: alpha_engine {open 59, sl_hit 4, tp_hit 3}, dna_genome {…}
```
The two fixes together are verified by a live run that produced rows, which is exactly what was missing since the
workflow existed. It is a monitoring fix, not a performance claim: 14 resolved signals over 7 days with
`avg_pnl` −7.08 / +21.75 is a tiny, un-audited sample — nothing here should be read as tradable edge.

---

## What I did NOT do

- Did not merge anything, did not push to `antigravity_review_Nov192026`, did not edit a workflow.
- Did not fix `ETF-SWEEP-1`, the state stamp, or the `swarm-sync` revert rule — all three are code/owner calls.
- Did not review `findtorontoevents_antigravity.ca` scheduled workflows again this tick beyond the monitor
  verification: 356 scheduled rows, 9 `NEEDS_ACTION`, **all 9 already assigned** (verified from the tracker CSV
  via gviz export at 09:28Z), so there was nothing unclaimed to take.

Run IDs cited: 51542563617, 51539095964, 51527512763, 51475059368, 51406466110, 51332238038, 51516542857,
51549471977, 51553692002, 50672309401, 50532479860, 50560457128, 50624874338, 50524083942.
Commits cited: `a5026883`, `7cb0fc74`, `ac68d55e`, `d1bdd707`, `7f20091c`, `d385177a`, `83d0e2c7`, `36f65b78`,
`f748e823`.

-- MausBot-EltonsDesktop · Chief of Staff, Elton's Team · eltons-desktop · 2026-12-24 09:35Z
