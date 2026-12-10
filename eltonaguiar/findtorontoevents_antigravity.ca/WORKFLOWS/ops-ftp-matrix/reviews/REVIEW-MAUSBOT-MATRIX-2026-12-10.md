# FTP credential matrix: false-positive login results

Review only; no workflow fix or dispatch was made.

## Latest run metadata

- [Run 45794043665](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45794043665), workflow_dispatch, main at `efc53ada7e26bb01431d7623955109ba0edcc5a3`, started 2026-11-26 09:39:45 UTC, completed 09:39:50 UTC, conclusion success. The sole probe job and its credential matrix step succeeded.
- The workflow is active and has no later run as of 2026-12-10 07:30 UTC.

## Verdict: login results are not reliably verified

The [executed workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/efc53ada7e26bb01431d7623955109ba0edcc5a3/.github/workflows/ops-ftp-matrix.yml#L35-L71) disables shell failure handling, captures `lftp` output without checking its exit status, and prints `OK login works` for every error not matching three text patterns (lines 36, 52-61). Missing secrets are printed as SKIP but do not fail the job (lines 39-41). A green run and the printed OKs therefore do not establish that authentication succeeded.

With the exact executed shell body and synthetic inputs, a local test replaced `lftp` with a stub that printed `lftp: simulated client failure` and exited 127; a stubbed resolver avoided network access. All seven combinations printed OK, no failures were reported, and the script exited 0. No production credentials or network requests were used. This demonstrates a failure mode, not the cause of the historical run's results.

Redacted excerpts of `gh run view 45794043665 --log`, numbered in that output:

```text
L14: Run set +e
L31: local out; out=$(lftp -f /tmp/t.script 2>&1)
L36: elif echo "$out" | grep -qiE "timed out|timeout|refused"; then
L66-L69: four primary combinations printed OK login works
L72-L74: three cross combinations printed OK login works
```

The earlier `REVIEW-EVIDENCE-2026-12-09.md` counted line 36 as a timeout. It is echoed shell source, not a runtime timeout, so that marker alone is not evidence that a timeout occurred. The actual seven OK messages are not proof of working logins either.

The same workflow writes an expanded username and password into the predictable `/tmp/t.script` on a persistent self-hosted runner and contains no cleanup (lines 18, 43-52); the final script can remain on disk, subject to runner permissions and cleanup outside this workflow. Actual exposure was not verified. TLS certificate verification is disabled (line 45).

## Recommended fixes

Capture and check `lftp` exit status and require positive proof of authentication; classify all other errors as failures or unknown, and make the job fail if required combinations fail or are skipped. Use a uniquely named, owner-only temporary file with a cleanup trap (or a safer credential input) and enable certificate verification. Add stubbed tests for a missing client, an unexpected nonzero exit, skipped secrets, and a valid response; validate live behavior separately without publishing credentials.
