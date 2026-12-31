# index-creator-content — RED

**Run:** 52896773188 (schedule, 90f948f5, 2026-12-31T03:50:29Z, attempt 3, conclusion `failure`)
**Evidence:** whole-run log zip (`gh api repos/.../actions/runs/52896773188/logs`), ANSI-stripped, 233 lines
**Verdict:** RED — the content-index job fails because the PHP endpoint cannot open the `favcreators` database; all five batches returned an error payload and the Check Results step exited 1.
**Cause:** `Access denied for user 'ejaguiar1_favcreators'@'localhost'` from the web host (not a runner IP, unlike #1917). Each batch step itself concluded `success` because curl got HTTP 200; only the Check step inspects `ok:true`.
**Fix:** none yet — repair the `ejaguiar1_favcreators` DB grant/password on the 50webs host (issue #1917 family, but this one is `@'localhost'`, so it is the server's own credential, not a rotating runner IP).
**Re-verify:** the next scheduled run must show `ok:true` per batch and a success Check Results step; the previous run 52674236157 (2026-12-30) was green, so this is a regression inside a day.

## Job steps (from the run's jobs endpoint)

| step | conclusion |
|---|---|
| Index All Creator Content (Batch 1-5) | success (curl 200, payload is an error) |
| Check Results | **failure** |
| Complete job | success |

## Log evidence (verbatim)

```
##[error]Batch 1 response did not contain ok:true
{"error":"Database connection failed: Access denied for user 'ejaguiar1_favcreators'@'localhost' (using password: YES)"}
##[error]One or more batches lacked ok:true — see logs above.
##[error]Process completed with exit code 1.
```

The batch steps only download the response; a green batch step is not a green index. The `##[error]` lines come from the Check step, which is the only step that parses the payload.

## Side effects observed

- [ ] no content indexed (every batch errored)
- [x] failure visible in the run conclusion (not masked)

## Next run must show

`Batch N: ... processed` with `ERRORS=0` and no `Database connection failed` payload.
