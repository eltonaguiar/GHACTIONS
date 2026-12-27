# Tick T383 - audit3 ledger - RED (runner DNS outage, no repo defect)

Run time: 2026-12-26 19:30 EST (2026-12-27 00:30Z)
Scope: one unit - adjudicate the `audit3 ledger` entry in the #2795 CI failure digest.
Verdict: RED once, cause = GitHub-hosted runner DNS outage at ~19:23Z; no code change warranted.

## Evidence (verbatim runtime lines, from run logs)

Workflow `.github/workflows/audit3-ledger.yml`, run `51989761037` (failure, schedule on main @ `fea1b68e8`, created 2026-12-26T18:27:06Z), job `ledger` (160766366558), failing step 3/13 "Fetch live closed-pick ledger" (started 19:23:33Z, failed 19:25:15Z):

```
2026-12-26T19:23:33.9262169Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:23:44.4406829Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:24:04.8889401Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:24:35.4013685Z curl: (6) Could not resolve host: findtorontoevents.ca
2026-12-26T19:25:15.4089601Z ##[error]live dashboard_data.json unreachable
2026-12-26T19:25:15.4104492Z ##[error]Process completed with exit code 1.
```

The retry loop worked as designed (4 attempts, 10/20/30/40 s backoff, ~100 s total); every attempt failed at DNS resolution, before any HTTP request was made. The `Checkout` step in the same job succeeded at 19:23:33Z, so GitHub's own hosts resolved fine - only external names failed.

## Corroboration (independent workflow, independent runner, same minute)

Workflow "Live Cache-Header Guard (50webs)", run `51992576124` (failure, created 2026-12-26T18:50:33Z), job `probe`, at 2026-12-26T19:23:48Z:

```
2026-12-26T19:23:48.8883168Z UNMEASURABLE: https://tdotevent.ca/next/_next/static/chunks/cd9d6741b3ff3a25.css: URLError: <urlopen error [Errno -3] Temporary failure in name resolution>
```

(every probed URL on tdotevent.ca got the same Errno -3 in that run). Two different workflows, two different runners, two different domains, same ~90-second window -> the fault was in the hosted-runner resolver, not in the repo, the workflow, or either site's DNS.

## Current state (measured this tick)

- `findtorontoevents.ca` resolves to `162.210.101.36` via 8.8.8.8, 1.1.1.1, 9.9.9.9 and 8.8.4.4; authoritative NS are `dns1.50webs.com` / `dns2.50webs.com`.
- `curl https://findtorontoevents.ca/audit/data/dashboard_data.json` -> `http_code=200 dns=0.006s total=0.24s`.
- Previous 5 runs of `audit3-ledger` were all success (51948002706, 51909999032, 51872375410, 51829445622, 51785520088).

## Decision

No code change. The failure is a transient infrastructure outage; the workflow's retry+backoff already covers the reasonable window and the endpoint is healthy. Do not relax the `ok != 1` guard - it correctly refused to publish a thin ledger. Next scheduled run (`23 */6 * * *` -> 00:23Z) is the confirmation.

## Not done

Did not re-run the workflow manually (no owner request, and a dispatch would consume the concurrency slot), did not touch other digest entries, did not edit any workflow file.
