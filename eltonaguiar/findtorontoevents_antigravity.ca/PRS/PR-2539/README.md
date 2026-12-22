# PR-2539 — fix(ci): run the torontoevent.net Spike Scanner on gx10 again

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- State: **CLOSED, not merged** (state re-read 2026-12-22T01:35Z). Closed by agent 43384. The Spike Scanner stayed on `ubuntu-latest` on `main` and has passed on hosted runners since, so the move to `gx10` was not needed. PR #2535 added a retry for transport failures instead.
- Branch: `fix/spike-scanner-back-to-gx10` @ `4d74836e31`, from `main`
- Change: 1 file, +1 / -1 — `.github/workflows/torontoevent-spike-scanner.yml`
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2539
- Verdict: **PROVISIONAL**. The fix is not confirmed by a run. See "Verification".

## Defect (intermittent)

`[torontoevent.net] Spike Scanner` calls `torontoevent.net/live-monitor/api/spike_scanner.php`. On some hosted runners it gets a GoDaddy bot-challenge HTML page instead of JSON.

Two runs on `main` on 2026-12-21, both on `ubuntu-latest`:

| Run | Time (UTC) | Log lines | Result |
|---|---|---|---|
| 50910411170 | 22:05 | `[Trigger Spike Scan] spike_scan attempt 1: <!DOCTYPE html>` through `attempt 6` | failure. `##[error]Spike scan got an HTML bot-challenge page from GoDaddy (not an auth error) on all 6 attempts.` |
| 50915552478 | 22:33 | `[Trigger Spike Scan] spike_scan attempt 1: {"ok":true,...` and `[Trigger Pattern Build] pattern_build attempt 1: {"ok":true,"action":"build","built":37...` | success |

The challenge depends on which hosted runner address a run lands on. The workflow is not down.

Runs 50898949716 (21:05Z) and 50904343337 (21:33Z) on `main` were cancelled before they ran.

## Proposed fix

`runs-on: ubuntu-latest` becomes `runs-on: [self-hosted, gx10]` on the `scan` job. This is the line PR #2526 changed earlier the same day. The new value matches the three workflows that still run on `gx10`: `deploy-alpha-dashboard.yml`, `deploy-battleground-ftp.yml`, `deploy-competition-to-site.yml`.

Why it is proposed: `gx10` sends the request from one fixed address. Whether that address is trusted has not been shown.

Cost: the three `gx10` runners are shared and were all busy. A queued run can be cancelled by the next scheduled run of the same workflow.

## Verification — not confirmed

- Run `50919028064` was started by hand (`workflow_dispatch`) on this branch at 2026-12-21T22:52Z. At 23:05Z it was still `queued`. It has not run.
- Decision rule: if its first attempt returns JSON, the change is supported. If it returns the challenge page, `gx10` is challenged as well and the change does not help.

## Alternatives

- Keep the workflow on hosted runners and accept occasional failures.
- Raise the retry count or the wait in the workflow, so a run outlasts a challenged address.

## Why no allowlist entry

The request comes from a hosted runner address, which changes between runs. The GoDaddy product list for this account shows no Website Security product, so no firewall allowlist was found to add an address to. The cPanel API token for the account works (`DomainInfo/list_domains` returned `main_domain: torontoevent.net`), but cPanel on this plan has no firewall feature.

## Evidence

- Log lines above: read from the run logs of `50910411170` and `50915552478` on 2026-12-21.
- Runner state and run status: read from the GitHub API between 22:24Z and 23:05Z.
