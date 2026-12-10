# Closed Picks Command: review 2026-12-10

**Verdict: NEEDS_ACTION; workflow is disabled manually.** Review only; no workflow or application fix was made.

## Current state and latest run

- GitHub workflow ID 283086387 reports `disabled_manually`, last updated 2026-12-09T03:52:51Z. The tracker labels it `ACTIVE_WORK`, which does not reflect that state. It is dispatch-only; do not enable without a separate decision.
- Latest run [45875901667](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45875901667), attempt 1, main commit `cbf73a45bf761ac48e056300b58595abeca5cf37`, completed successfully on 2026-11-26 at 18:26:54 UTC. Its job 140102779553 ran for about 38 seconds.
- Redacted `gh run view --log` lines 277-280 report an available master-picks channel and `Closed picks summary sent successfully (30d)`. They do not include the posted payload or count, so they cannot prove that the summary contained trades. At that run's commit, [router lines 1106-1133](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/cbf73a45bf761ac48e056300b58595abeca5cf37/signal_aggregator/picks_router.py#L1106-L1133) treat Discord HTTP 204 as success, including an empty-data message. The two module-not-found strings cited in the older review are comments in the echoed shell script, not errors in that run.

## Current code: valid timestamped trades can disappear

- At main commit `128dca96b2f10e9daef275505e9223452e717861`, [get_recent_history lines 326-336](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/128dca96b2f10e9daef275505e9223452e717861/signal_aggregator/master_picks_tracker.py#L326-L336) compares a naive UTC cutoff with timestamps parsed from ISO strings. `Z` and offset timestamps produce aware datetimes; comparison raises `TypeError`, which the bare `except` silently skips.
- Reproduced by executing that exact extracted method with three current timestamps: the naive timestamp was returned, while otherwise equivalent `Z` and `+00:00` records were omitted. This is a code-level reproduction, not proof that the 2026-11-26 run encountered affected records.
- [Formatting lines 666-675](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/128dca96b2f10e9daef275505e9223452e717861/signal_aggregator/master_picks_tracker.py#L666-L675) turns an empty result into a Discord message saying no closed picks were found; it hard-codes 30 days even when another lookback was requested. Thus a successful delivery can be misleading about the data or requested window.

## Recommended fixes

Normalize parsed and cutoff timestamps to aware UTC, explicitly report malformed records instead of silently discarding them, and test naive, `Z`, and offset timestamps. Make the empty-result message use the requested lookback and distinguish genuinely empty data from read/parse errors. Before re-enabling, verify the expected data source and actual Discord payload. Pin dependencies or add a pip cache if this manual workflow becomes frequent; the latest run spent about 11 seconds installing dependencies.
