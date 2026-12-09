# daily-picks-snapshot — GREEN_VERIFIED (was SILENT_FAILURE; my earlier read was wrong)

**Run:** 48342512073 (2026-12-09T15:55Z on `main`, conclusion: success)
**Correction:** this workflow is an **HTTP probe**, not a producer. Its output is not its own data.

## What it actually does

```yaml
- name: Generate daily picks snapshot
  run: |
    RESULT=$(curl -s --max-time 30 "https://findtorontoevents.ca/live-monitor/api/daily_picks.php?action=all&snapshot=1&key=…")
    …
        if not d.get('total'):
            print('::error::Snapshot is empty (total == 0) - upstream daily_picks.php returned no picks')
            sys.exit(1)
```

It calls the live endpoint, prints the counts the server returns, and **exits 1 when the snapshot is empty
or the call fails**. That is a correct alerting probe: run 48342512073 shows `Total: 51` and passed, which is
the probe's contract being met.

## What I got wrong

My earlier note treated `30d: 0 trades, 0% WR` and `0 winning trades (7d)` as this workflow's defect. They are
**the server's numbers**, echoed by the probe. A monitor that faithfully reports bad upstream data is working;
the defect is in `daily_picks.php` and the ledger behind it, which no Actions job can fix.

## Caveat that does belong to this workflow

Three of the four steps carry `continue-on-error: true`:

- `Verify crypto picks` (`action=crypto`)
- `Verify momentum picks` (`action=momentum`)
- `Verify recent wins` (`action=wins`)

So only the snapshot step can fail the run. If `?action=crypto` starts returning an error, the job stays green
and the only evidence is a line like `Crypto: {…error…}`. Those three are informational checks, but a monitor
whose three of four checks cannot fail should say so — or drop `continue-on-error` on the one that matters most.

## What the next run must show

`Total:` non-zero and exit 0, and ideally a non-zero `30d: N trades` once the upstream ledger resolves picks
again. If `Total:` ever prints 0, this workflow will fail — that part is already right.
