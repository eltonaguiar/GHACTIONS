# Correction: there are ZERO bare `push:` triggers — my "4 unscoped" list was wrong twice over

**Checked 2026-12-10T14:15Z.** Retracts the optimisation I proposed an hour ago ("`deploy-pages` and `ops-log-audit` fire on
every push with no paths filter").

## What the active workflows actually declare

Reading `on` correctly (`d.get("on", d.get(True))` — PyYAML maps a bare `on:` key to boolean `True`), restricted to rows whose
`workflow_state` is `active`:

| push scoping | workflows |
|---|---|
| **bare push (fires on every main push)** | **0** |
| `branches` only | 3 — `ci`, `ops-log-audit`, `protected-path-guard` |
| `paths` only | 5 |
| `paths` **and** `branches` | 48 |
| no push trigger | 321 |

## Both errors in the earlier list

1. **`ops-log-audit` is branch-scoped, not bare.** Its trigger is
   `push: branches: [ops/log-audit]` — it does not fire on main pushes at all. My check only looked for `paths`/`paths-ignore`
   and treated the absence of *those* as "bare", which ignores the other legitimate scoping key.
2. **`deploy-pages.yml` is not on main.** Only `deploy-pages.yml.disabled` exists, and it is `not_in_api` in the corpus. My
   fetch of the active path returned a 404 body that I base64-decoded into garbage rather than checking the HTTP result — the
   decoded text was visible nonsense and I printed it instead of failing.

So `ci` and `protected-path-guard` are the only two workflows that answer every push to main, and for both that is the point —
`ci` is CI and `protected-path-guard` is a deletion guard. **There is no paths-filter optimisation to make here.** The proposal
is withdrawn.

## What this leaves of the burst explanation

Still standing, and independent of this correction: **the zero-job class is trigger-scoped** — 192 of 227 push runs versus
**0 of 32 scheduled runs** in the same window. That is measured from run objects, not from parsing YAML, so the parser errors
above do not touch it.

What is now *open* again is the fan-out: one push event at sha `73ce5df9` produced runs for 355 distinct workflows, and the
commit itself changed only two files. Since 48 workflows gate on `paths` **and** `branches`, the plausible cause is that the
push carried **many commits** whose combined paths matched many filters — but I have not verified that, so it stays a
hypothesis, not a finding.

## Third self-correction in one cycle, and the pattern

| claim | what was wrong |
|---|---|
| the 48/day tier is 768 runs/day | parsed the stored snapshot, not live YAML (3 crons had been halved) |
| 214 zombies | cron parser ignored day-of-month and day-of-week (35x overstatement) |
| 4 bare push triggers (later: 2 needing a paths filter) | didn't know `branches:` scoping; decoded a 404 as a file |

Each was a *measurement* mistake, not a judgement one, and each was caught by checking against a known total or a second
source. The rule that has actually paid off all session: **state the denominator before trusting the numerator** — 31 of 447,
214 of 214, 4 of 4 all looked plausible and were wrong.
