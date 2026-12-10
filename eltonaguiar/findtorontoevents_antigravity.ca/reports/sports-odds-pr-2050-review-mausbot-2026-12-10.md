# PR #2050 review: fetch can still succeed without odds

Reviewed 2026-12-10 against PR head `82dfa8af582365ba1f76f9350ca9a65007e19827`.
Review only; no workflow fix or merge.

## Verdict: needs changes

The PR correctly fails the fetch step on transport errors, invalid JSON and a
top-level `ok: false`. However, it still accepts `ok: true` when all vendor
requests fail or SQL inserts fail. The endpoint records those failures inside
`sport_details` and unconditionally emits `ok: true` after its loop:

- [sports_odds.php:311-327](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/82dfa8af582365ba1f76f9350ca9a65007e19827/live-monitor/api/sports_odds.php#L311-L327)
  records vendor errors on zero-event sports and continues.
- [sports_odds.php:466-480](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/82dfa8af582365ba1f76f9350ca9a65007e19827/live-monitor/api/sports_odds.php#L466-L480)
  exposes insert failures in the sport detail.
- [sports_odds.php:504-514](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/82dfa8af582365ba1f76f9350ca9a65007e19827/live-monitor/api/sports_odds.php#L504-L514)
  always sets `ok` true at that point.
- [sports-betting-refresh.yml:85-102](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/82dfa8af582365ba1f76f9350ca9a65007e19827/.github/workflows/sports-betting-refresh.yml#L85-L102)
  checks only `ok` and prints counts, omitting these failure fields.

Executed the PR's actual fetch step in `bash -e -o pipefail`, replacing curl
with a deterministic stub. A top-level `ok:true` payload with an NBA vendor
`error` and zero odds exited **0**; one with `insert_failures:20`, three events
and zero odds also exited **0**. An `ok:false` control exited **1**. Payloads
were synthetic; no production request was sent. The result demonstrates a
remaining false-success path, not proof either event happened in a live run.

Make the endpoint or caller surface per-sport vendor errors and insertion
failures as an actionable failure/degraded state, while explicitly
distinguishing legitimate `no_events` or successful failover. Add tests for
all-provider failure, SQL failure, a quiet slate and successful fallback.

## Historical context and current scope

[Scheduled run 43779773270](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/43779773270)
concluded success despite logging the missing API keys at line 90 in
`gh run view --log` output (and `unauthorized` at line 111). This predates
the PR and is not evidence that the revised step ran. The workflow is
currently manually disabled and its schedule is commented out; this finding
concerns the proposed manual revival, not an active schedule.

At review time all completed PR checks shown were successful except the
intentionally skipped Gitleaks tree scan; GitHub reported mergeability
`UNKNOWN`. The [existing incident](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/1972)
tracks stale odds and remains open.
