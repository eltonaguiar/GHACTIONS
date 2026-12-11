# torontoevent-rapid-validation — RED (2026-12-11)

**Run:** 48797706150 · schedule · main · 2026-12-11T14:00Z · conclusion `failure`
**Step:** `Trigger validation on torontoevent.net server`

## Cited log line

```
Status: FAILED
Error: fatal: Uncaught mysqli_sql_exception: Access denied for user '***'@'132.148.176.163'
       (using password: YES) in /home/od9pbhr321dt/public_html/rapid_validation/api/run_validation.php:66
```

## Mechanism

The trigger step POSTs to the endpoint and reads a `Status:` field from the JSON body. The endpoint
itself throws while connecting to MySQL, so this is an authentication failure *inside* the PHP app, not a
transport failure. It is the same shape as the pre-#2021 state (password literal out of sync with the DB),
now on the `.net` host: the requesting IP `132.148.176.163` is a GitHub-hosted runner, and the server
rejects that user/password pair.

## What the next run must show

A green run needs `Status: SUCCESS` with `db: connected` in the body — not merely HTTP 200, because the
endpoint returns 200 with a failure payload.

## Fix direction

Re-derive this host's DB password the same way #2021 did (from repository secrets, not a committed
literal), and apply it to `public_html/rapid_validation/api/` on the `.net` host. Verify by re-running
this workflow once, not by poking the endpoint from a whitelisted IP.
