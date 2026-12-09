# The frequency question is closed — `ci` must not be filtered, and my cost framing was half wrong — 2026-12-09 (wakeup 37)

## Correction 1: `ci` must NOT get a path filter
In wakeups 35 and 36 I named `ci` (489 runner-min/day) "the next lever". That was based on run count,
not on what the job checks. The `build` job in `ci.yml` ends with:

```python
payloads = sorted(glob.glob("audit_dashboard/data/*.json"))
for f in payloads:
    json.loads(pathlib.Path(f).read_text(encoding="utf-8"), parse_constant=reject)
```

It validates **every deployed payload as strict JSON, rejecting `NaN`** — and the comment above it records
why: *"its generator emitted NaN and is fixed, so every deployed payload must now be strict JSON with no
exceptions."* `audit_dashboard/data/*.json` is precisely what the data commits touch. **A path filter on
`ci` would blind the only gate that checks the payloads actually deployed.**

The `lint` job likewise compiles every tracked `.py`, runs ruff F821 over the whole tree, and validates
every workflow YAML — whole-tree checks by construction.

At 1.1 min/run this is cheap, justified work. **Recommendation withdrawn.**

## Correction 2: `ops-log-audit` is not a main-push workflow
My 79 runner-min/day figure for it came from a run count, not from its trigger:

```yaml
on:
  push:
    branches: [ops/log-audit]     # a side branch, not main
  schedule:
    - cron: '5-59/30 * * * *'     # every 30 min, 3 shards
```

And it runs `runs-on: [self-hosted, gx10]` — **the user's own machine, not a GitHub runner**. So its
minutes are gx10 time, not hosted minutes, and it never fires on a main push. It is not part of the push
fan-out I was optimising.

## Correction 3: which runner the fleet uses
The fleet pattern is `runs-on: ${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`. I had been treating
those as hosted minutes without checking:

```
repos/.../actions/variables → 7 variables, ACTIONS_RUNNER_LABEL is NOT among them
```

So the fleet runs **GitHub-hosted `ubuntu-latest`**, and on a **public** repo those minutes are free.
Explicitly self-hosted workflows: **10**, all of them ops/smoke tools —
`ops-ftp-{docroot-probe,docroot-test,locate,matrix,names,php-test}`, `ops-htaccess-audit`,
`ops-log-audit`, `runner-smoke-test`, `runner-smoke-test-linux`. **Self-hosted load is essentially one
scheduled workflow.**

## So: can the frequency be reduced? Almost no, and here is the ledger
| push-triggered without a path filter | status |
|---|---|
| `protected-path-guard` | **fixed this run** (`ce7af9d6`) — filtered to its three guardable roots |
| `ci` | **must run** — validates deployed payload JSON on every data commit |
| `deploy-pages` | **not live** — `deploy-pages.yml.disabled`, `not_in_api` |
| `ops-log-audit` | **not a main push** — `push` is scoped to branch `ops/log-audit`, self-hosted |

That is the whole list. 55 of 59 push-triggered workflows already had path filters; the remaining
apparent gaps are one "must run", one dead file, and one side-branch job. **The push-triggered load cannot
be reduced further without losing coverage.** What is left is not frequency but **duration**.

## What is left, and it is a duration problem
`audit-dashboard.yml`: **80.7 min/run**, 9.5 runs/day, **65% non-success** (26 success / 6 failure /
6 cancelled / 2 in flight in the last 40), with **14 of those 40 being manual `workflow_dispatch`** —
agents re-running it by hand. That is ~764 runner-min/day, half the measured load of the busiest ten, and
a third of it fails. Fixing it means shortening a single run, not deleting a schedule.

## Dead in three independent ways
`ai-tournament-pipeline` is: present as YAML, **`AI_TOURNAMENT_PIPELINE_ENABLED = false`** in repo
variables, and **`disabled_manually`** in Actions. Three separate switches, all off, and a YAML-only audit
sees it as active. It is the cleanest example of why the corpus's `workflow_state` must be read from the
API rather than inferred from the file.

Related live flags worth knowing when judging "value": `FOREX_HARD_DISABLE = 1`,
`ETF_VERIFIED_DUAL_MOMENTUM_ENABLED = shadow`, `CRYPTO_PRODUCTION_BLOCK_LONG = 1`,
`HF_GATE_EQUITY_BANNED_SOURCES = stocks_competition,fast_stocks_competition,multi_asset_institutional,kimi_signal_tracking,ml_bg_system_f`.
These are consumed in Python, not in workflow YAML, so a workflow-level audit cannot see them: the
scanner still runs and still commits picks that the gate then discards.
