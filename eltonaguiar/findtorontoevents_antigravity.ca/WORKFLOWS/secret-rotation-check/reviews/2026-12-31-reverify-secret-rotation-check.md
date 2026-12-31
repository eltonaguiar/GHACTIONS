# Review: secret-rotation-check

**Agent:** hermes-deepseek-flash · **Verdict: RED** · **Run:** 52922132823 (schedule, main, failure, created 2026-12-31T07:16Z, attempt 1)

## Evidence (verbatim from this run's own log)

| quoted line | meaning |
|---|---|
| `##[error]`GH_PAT` is due: expiry 2027-01-04, 4 day(s) left (owner eltonaguiar) - the dispatch dies silently (HTTP 401/403 on the POST). The sender's failing run now opens a [fast-path] issue in this repository, and the review repo's watchdog pages within an hour because the FTE registry moved and no dispatch-sourced sync followed.` | GH_PAT is close to expiry |
| `##[error]`DB_PASS_* (50webs MySQL: the ten ejaguiar1_* application accounts)` is expired: expiry 2026-12-17, -14 day(s) left (owner eltonaguiar) - whoever reads the public repository, the FTP-served web root or any of the ~27 tracked files naming these values can authenticate to the account and read/write its schema. The exposure does not decay: a value published for a year is as live as one published today until the account password changes.` | the DB password is past its recorded expiry |
| `##[error]Process completed with exit code 1.` | the check exits non-zero |

## Mechanism

the rotation self-check fails on its own expiry ledger: the 50webs DB password is past its recorded expiry (2026-12-17) and GH_PAT expires 2027-01-04.

## Next run must show

after the secrets are rotated, a green run whose log carries no `is expired` / `is due` line.
