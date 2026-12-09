# Non-scheduled census: 97% of the minutes sit in 15 workflows, and one of my own counts was wrong — 2026-12-09 (wakeup 36)

## The census (94 non-scheduled workflows, 2026-12 usage export)
| runs in window | workflows | minutes | of which state=active |
|---|---|---|---|
| 0 | **52** | 0 | 28 |
| 1–3 (one-offs) | 10 | 28 | 9 |
| 4–20 | 11 | 143 | 11 |
| 21–100 | 6 | 711 | 6 |
| **>100** | **15** | **25,471** | 15 |
| total | 94 | 26,353 | 69 |

**25,471 of 26,353 minutes (97%) come from 15 workflows.** The other 79 non-scheduled workflows cost 882
minutes in the whole export window. Any statement about "the cost of the non-scheduled estate" is a
statement about those 15.

## Is there harm in keeping the zero-run ones enabled?
Mostly no — and it differs by trigger, which the corpus's single "active" flag hides:

- **`workflow_dispatch`-only (≈40 of the 52):** they cost nothing until invoked. No runtime harm,
  no queue pressure, no failure noise. They are inert tools.
- **`workflow_call`-only (3):** helpers; they cannot run on their own.
- **`.disabled` files (e.g. `deploy-pages.yml.disabled`, `mysql-q001-sync.yml.disabled`,
  `ml-gatekeeper-ab-bootstrap.yml.disabled`):** truly inert; the corpus marks them `not_in_api`.

The harms that do exist are not runtime:
1. **Denominator inflation.** 94 non-scheduled / 442 files reads as a coverage failure; the actionable
   set is the 15 + the guards.
2. **Stale evidence attaches to them.** Every one carries a `REVIEW.md`; because those are the 192-byte
   scaffolds, a dead workflow looks reviewed.
3. **One is genuinely silent.** `strategy-performance-no-regression` is `workflow_state=active`,
   `pull_request`-triggered, and last ran **2026-05-27** — a live gate with no runs for six months.
   That is indistinguishable from a working gate in any badge-based view.
4. **8 workflows are `disabled_manually` in Actions** — a state that exists only in the API and in no
   YAML, so a YAML-only audit sees them as active. One of them,
   `battleground-mass-backtest`, carries verdict `SILENT_FAILURE`.

## The 10 one-offs
| workflow | runs | min | last run | trigger |
|---|---|---|---|---|
| deploy-alpha-dashboard | 1 | 1 | 2026-12-08T21:24:31Z | push, dispatch |
| deploy-fc-frontend | 1 | 1 | 2026-12-08T21:24:31Z | push, dispatch |
| deploy-friendtracker | 1 | 2 | 2026-12-08T21:24:31Z | push, dispatch |
| torontoevent-deploy-live-monitor | 1 | 2 | 2026-12-08T21:24:31Z | push, dispatch |
| deploy-fte-integrations | 2 | 2 | 2026-12-08T21:24:31Z | push, dispatch |
| discord-token-selftest | 1 | 1 | 2026-12-08T13:41:50Z | dispatch |
| queue-reaper-selftest | 1 | 8 | 2026-12-08T05:20:53Z | dispatch |
| won-pnl-contradiction-backfill | 1 | 2 | 2026-12-07T12:13:10Z | dispatch |
| guard-ops-workflows | 2 | 6 | 2026-12-02T18:06:53Z | push, dispatch |
| dispatch-registry-changed | 3 | 3 | 2026-12-08T20:43:43Z | push |

**Five of them ran at the identical second `2026-12-08T21:24:31Z`.** That is one push fanning out the
whole deploy suite — the same fan-out pattern I reproduced with my own one-file commit (`ce7af9d6` fired
six guards). A single commit that touches several deploy paths redeploys several separate sites within
one second, and each is a separate check that can fail independently.

## Correction to my wakeup-35 report
I listed three push workflows with no path filter: `ci`, `ops-log-audit`, `deploy-pages`.

**`deploy-pages` was wrong.** Its corpus `file` field is `deploy-pages.yml.disabled` — the workflow does
not exist in Actions at all (`not_in_api`, zero runs). I derived it from a YAML trigger parse, which
happily parsed the stored copy of a disabled file, and my run query for it errored rather than returning
zero, so nothing contradicted me.

**Live push workflows still lacking a path filter: two — `ci` (489 runner-min/day) and `ops-log-audit`
(79).** The lesson is the same one as the ETF revert: *the corpus stores `.disabled` files under the same
`WORKFLOWS/<slug>/latest/workflow.yml` path as live ones, so a trigger census must join on the `file`
field, not on the parsed YAML.* Left uncorrected, that error would have had me "fixing" a disabled file.
