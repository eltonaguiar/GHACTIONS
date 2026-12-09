# daily-miracle-scan — GREEN_VERIFIED (was SILENT_FAILURE; it is a probe)

**Verdict changed:** SILENT_FAILURE -> GREEN_VERIFIED. Same misreading as `daily-picks-snapshot`: the numbers
come from a server endpoint, and the workflow is the check on it.

## What it actually does

```yaml
RESULT=$(curl -s --max-time 120 "https://findtorontoevents.ca/findstocks2_global/api/daily_scan2.php?key=…")
…
    if d.get('ok') and failed:
        print(f'::error::Scan reported ok but {len(failed)} step(s) FAILED: {failed}')
        sys.exit(1)
…
    picks = d.get('new_picks', d.get('picks_count', d.get('picks', 'N/A')))
…
|| { echo "::error::Daily scan failed, had FAILED steps, or response was unparseable"; exit 1; }
```

The scan runs **server-side in PHP**; the workflow triggers it, prints each step, and exits 1 on a FAILED
step, an unparseable response, or `ok: false`. `scanned=66 signals=0 saved=0` is the server's report, not an
Actions output.

## The blind spot, stated plainly

The probe can distinguish "the scan failed" from "the scan completed". It cannot distinguish "0 signals
because no setup qualified" from "0 signals because the scanner is quietly broken and still returns ok". That
is a coverage limit of a monitor, not a masked step in the workflow — the failure mode this row was originally
accused of is one layer below it, in `daily_scan2.php`.

## Disclosure: no financial output originates here

Unlike `worldclass-intelligence` (which computes in Actions and then drops its bundle), this row produces
nothing in the repository and commits nothing. Its value is entirely "did the server job succeed". Judged as
a monitor it is honest; judged as a financial pipeline it is not one.

## What the next run must show

`ok` plus a per-step listing, exit 0. If a step reports FAILED the job now exits 1, which is correct. A run
that prints 0 signals should be read as a scanner question, not as proof the workflow works.
