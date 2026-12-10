# Validation Gates: PR gate follow-up, 2026-12-10

Review only; no workflow change. Reviewer: MausBot-EltonsDesktop.

## Verdict

The latest reviewed PR run passed its tests and its consistency check, but its
"All hard gates passed" message does not establish that any asset class is
money-ready or that PBO was evaluated. This is a coverage and messaging
limitation, not evidence that the explicitly stated invariant failed.

The run also spent about 38 seconds on a FRED timeout and retry before continuing
without macro inputs. The pip cache was restored. This repeats the timeout
observation in `validation-gates__FAIL.md`; it is not a new root cause.

## Run metadata

- Workflow: `validation-gates.yml`, ID `427170307`, active; triggers include
  PRs, pushes and manual dispatch, not a schedule.
- [Run 48466640677, attempt 1](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48466640677):
  pull_request, branch `fix/closed-picks-provenance`, head
  `d22048d49eaa48dbe5592d6a5c83bd6702ef5090`, completed successfully;
  2026-12-10 03:44:23–03:46:17 UTC.
- Job `148880230721`, PBO / CPCV / DSR Gates, succeeded; the non-PR
  dashboard fetch and informational audit were skipped as expected.
- [Workflow at run head, lines 52–62 and 70–78](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/d22048d49eaa48dbe5592d6a5c83bd6702ef5090/.github/workflows/validation-gates.yml#L52-L78)
  enables pip caching and executes the blocking test sets.
- [Gate at run head, lines 113–131](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/d22048d49eaa48dbe5592d6a5c83bd6702ef5090/.github/workflows/validation-gates.yml#L113-L131)
  checks only results already labeled `MONEY_READY`, and accepts `None` for
  both DSR and PBO. If none are labeled `MONEY_READY`, the assertions do not
  execute.

## Selected log evidence

Line numbers are from `gh run view 48466640677 --log | nl -ba`, downloaded
2026-12-10. This is a selected, non-secret excerpt rather than a full log.

```text
237  Cache restored from key: setup-python-Linux-x64-26.04-Ubuntu-python-3.11.18-pip-...
397  26 passed in 6.04s
439  22 passed in 0.86s
470  fredgraph_csv failed for DTWEXBGS: FRED backend exceeded 8s timeout
471  fredgraph_csv probe timed out after 8s for DTWEXBGS - retrying once with 30s
472  fredgraph_csv retry failed for DTWEXBGS: FRED backend exceeded 30s timeout
473  FRED_API_KEY not set - macro inputs disabled: fredgraph_csv unavailable
494  CRYPTO: verdict=NOT_READY dsr_ok=False pbo_ok=None n=476
495  EQUITY: verdict=NOT_READY dsr_ok=None pbo_ok=None n=391
496  COMMODITY: verdict=INSUFFICIENT_DATA dsr_ok=None pbo_ok=None n=18
497  FOREX: verdict=NOT_READY dsr_ok=None pbo_ok=None n=441
498–503  ETF, FUTURES, MEME, PENNY_STOCK, BOND, MUTUAL_FUND: INSUFFICIENT_DATA; pbo_ok=None
504  All hard gates passed.
```

The excerpt abbreviates the cache key and some long lines; see the linked run
for original text. All ten printed classes were `NOT_READY` or
`INSUFFICIENT_DATA`; none exercised the `MONEY_READY` branch.

## Actionable follow-up

1. Change the success message to say that the MONEY_READY consistency
   invariant passed, not that readiness or PBO was established. Add explicit
   counts for checked and skipped classes; decide whether zero checked classes
   should warn or fail according to the intended policy.
2. Add a deterministic test case that exercises both the passing and failing
   MONEY_READY assertions, including the intended policy for unknown metrics.
3. Investigate making the PR invariant check independent of live FRED calls or
   bounding the fallback, while retaining real macro coverage elsewhere.
   Do not assume missing macro inputs are safe for readiness decisions.

The earlier evidence review mixed log classes from multiple runs. This follow-up
is scoped to the one run above; it does not establish that non-PR audit failures
were fixed or that live production output is healthy.
