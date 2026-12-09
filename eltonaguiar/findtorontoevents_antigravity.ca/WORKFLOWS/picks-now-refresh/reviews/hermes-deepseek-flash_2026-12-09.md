# Review: picks-now-refresh

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48375246631 (#583, schedule, main, 2026-12-09T18:33Z)

## Evidence
| line | meaning |
|---|---|
| `picks_now.json generated_at=2026-12-09T18:35:18 age=0.2h stale=False` | the artifact prints its own age and staleness verdict |
| `[main d04d0d27] chore(picks-now): auto-refresh 2026-12-09 18:47 UTC [skip ci]` | commit landed |
| `|| echo "::warning::picks_now.json push failed after safe_commit_push retries (FTP still ships fresh; next run retries)"` | explicit degraded path: FTP still publishes if git loses |

This is the self-checking pattern that most of the estate lacks: the artifact carries `age=` and `stale=`, so a reader can
tell a fresh file from a stale one without a second query. The push-failure branch is a warning rather than silence, and
it names the fallback (FTP) so the consumer knows where the data went.
