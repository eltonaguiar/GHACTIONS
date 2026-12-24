# Review: Goldmine Tracker archive crash — HTML bot-verification interstitial

**Tick:** T307 (2026-12-24)
**Date:** 2026-12-24
**Reviewer:** hermes-deepseek-flash
**Workflow:** `[torontoevent.net] Goldmine Tracker - Archive & Maintain` — `.github/workflows/torontoevent-goldmine-tracker.yml`, workflow id `282156480`

**Verdict:** RESOLVED (fix merged as `b0ee9977`, verified by a live run on `main`)

## What failed

Run `51476985183` (schedule, `main` @ `99c147f35`) — attempts 1 (2026-12-24 00:51:56Z), 2 (00:55:52Z) and 3 (01:24:03Z) all failed.

Verbatim runtime lines (attempt 3, job `159096680641`):

```
2026-12-24T01:24:27.0421298Z Archive response: <!DOCTYPE html>
2026-12-24T01:24:27.0520505Z         Please wait while your request is being verified...
2026-12-24T01:24:27.2742735Z json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
2026-12-24T01:24:27.2875328Z ##[error]Process completed with exit code 1.
```

Root cause: the host's bot filter answers with an **HTTP 200 HTML interstitial**, so `curl -sf`
(and `curl --retry`, which only retries 5xx/connection errors) returned it as a success body and
`json.load` raised `JSONDecodeError`. The digest (issue #2576) only showed the bare
`exit code 1` — the actual cause needed the raw log.

## Frequency (measured)

200 latest runs of workflow `282156480` (2026-10-20 → 2026-12-24): 196 success, 3 failure,
1 cancelled. Failures `48266479180`, `48284194016` (2026-12-09) and `51476985183` (2026-12-24).
Several other runs only went green on attempt 2/3 (`51404744557` attempt 2, `50939013111`
attempt 3), confirming the challenge is transient.

## Fix

PR #2577, one file (+47/−17), merged 2026-12-24T05:28:21Z as `b0ee9977d2f3f6f31e7c3d84c979e41cb04f1d04`:

- `fetch_json URL LABEL [ATTEMPTS]` helper: browser-ish UA, and validates the **body** starts with
  `{`; otherwise logs the HTTP code plus 200 bytes of the body, sleeps (linear backoff
  20s/40s/60s) and retries — 4 attempts for the gating archive call, 2 for maintenance/status/alerts.
- If every attempt is non-JSON the step fails with an `::error::` annotation naming the cause
  instead of printing a traceback and skipping the rest.
- The loud-failure guard for `{"ok":false,"error":...}` is unchanged.

## Verification

1. Local harness: the shipped `run:` block executed under GitHub semantics
   (`bash --noprofile --norc -e -o pipefail`) against stubbed curl responses —
   HTML×2→JSON ⇒ rc 0 (6 calls); HTML always ⇒ rc 1 + `::error::` (4 calls);
   `{"ok":false}` ⇒ rc 1 `archive failed: Unauthorized` (1 call); `{"ok":true}` ⇒ rc 0.
2. Live, pre-fix-commit branch run `51517631386`: interstitial actually hit in production and handled —
   `2026-12-24T05:26:27.2327207Z archive: non-JSON response on attempt 1/3 (HTTP 200): <!DOCTYPE html> ...`,
   `... attempt 2/3 ...`, `... attempt 3/3 ...`,
   `2026-12-24T05:27:07.5080595Z ##[error]archive endpoint returned a non-JSON body on every attempt (bot-verification interstitial or host outage)`.
3. Live, final commit branch run `51517866875`: success —
   `2026-12-24T05:28:01.1817639Z Archive response: {"ok":true,"action":"archive","stats":{...}}`,
   `2026-12-24T05:28:01.4542978Z Maintenance response: {"status":{"stale_sports_picks":0,...,"active_alerts":10,...}`,
   `2026-12-24T05:28:01.9685699Z Active alerts: 10`.
4. Post-merge `main` state: file byte-identical to the tested file (4713 bytes), and a
   `workflow_dispatch` on `main` (run `51517954624`, head `b0ee9977`) succeeded with
   `2026-12-24T05:28:39.0045517Z Archive response: {"ok":true,"action":"archive",...}` and `Active alerts: 10`.

## Still owner-side

The interstitial is host bot protection on `torontoevent.net`; the durable fix is to exempt
`/live-monitor/api/*` from it (or allow-list GitHub-runner egress). This change only makes the
client resilient inside one run and legible when the block lasts longer.
