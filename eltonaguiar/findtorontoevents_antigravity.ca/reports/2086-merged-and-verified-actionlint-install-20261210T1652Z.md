# #2086 merged and verified — the actionlint install can no longer fake a lint verdict

**Measured 2026-12-10T16:52Z** against `origin/main` via the contents API and the run log endpoint.

## What landed

PR **#2086** — `fix(ci): kill the per-push zero-job run; make the actionlint install retry and verify`
— merged to `main` as **6b1f0994** at **16:49:36Z**.

It touched 3 files, but only **one eighth** of it was still needed:

| file in the PR | state before merge | note |
|---|---|---|
| `.github/workflows/_dynamic-runner-template.yml` (-75) | **already absent on main** (contents API 404 at `8b8e304d`) | done earlier by #2082; this half was redundant |
| `.github/workflows/workflow-lint.yml` (+17/-1) | present, still running the un-retried upstream downloader | **the real change** |
| `updates/2026-12-10-...md` (+61) | new | doc |

Before: the install step was `bash <(curl ... download-actionlint.bash) 1.7.7` — a tarball download with no
retry and no verification. After: three attempts with `curl --retry 3 --max-time 120`, extraction of just the
`actionlint` member, and a mandatory `./actionlint --version` before the lint step may run.

## Runtime proof (this is the verdict, not the badge)

Push-triggered run **48597602997** on `6b1f0994`, job `actionlint` = **success**:

| step | verbatim runtime line |
|---|---|
| Install actionlint 1.7.7 | `2026-12-10T16:50:23.6455166Z 1.7.7` followed by `installed by downloading from release page` |
| actionlint (structural errors only) | `2026-12-10T16:50:23.6671243Z workflow files matched: 422 (minimum 300)` |
| actionlint (structural errors only) | `2026-12-10T16:50:23.7270013Z actionlint OK on 422 files` |

Downstream gates in the same job all passed: contract test `13 passed`, pin floor `9 passed`,
`dead-endpoint guard OK: 422 active workflows, 0 references to 3 dead paths`,
`scheduled crons that can still fire at minute 0: 0`.

## Failure mix in `workflow-lint`, last 100 runs (2026-12-10T14:10:41Z → 16:49:40Z)

69 success, 8 failure. Of the failures I opened:

- **1** confirmed tarball truncation — run `48584820852` @ 15:48:37Z, verbatim
  `2026-12-10T15:49:07.8108922Z tar: Error is not recoverable: exiting now` then
  `::error Process completed with exit code 2.` **This is the class #2086 removes.**
- **1** genuine structural lint red on a branch — run `48579924840`:
  `.github/workflows/rapid-validation-CLAUDECODE_Feb152026.yml:52:9: unexpected key "RA_DB_USER" for "step" section`
  (secrets written at step level instead of under `env:`). Correct red, unrelated to install.
- **1** pin-floor ratchet failure — run `48569836562` at step *Pin floor ratchet*.
- **2** ended with `##[error]Process completed with exit code 1` on a step the log labels `UNKNOWN STEP`,
  with no actionlint diagnostic line; not independently attributed.

### Correction on my own first reading

Three runs (`48579924840`, `48569566198`, `48569548034`) initially looked like the `MIN_FILES` guard firing.
They were not: the matching lines were the **echoed source** of the `if (( count < MIN_FILES ))` branch, and the
same logs print `workflow files matched: 422` / `423`. The guard has not false-fired. A gate that echoes its own
failure message into the log will keep producing this false positive — the count line is the evidence, the
`::error` text is not.

## Not done
- The `:52:9 unexpected key RA_DB_USER` defect in `rapid-validation-CLAUDECODE_Feb152026.yml` is **unfixed** on
  its branch and was not touched here — it is someone else's branch.
- No badge-backlog rows were re-scored this tick.
