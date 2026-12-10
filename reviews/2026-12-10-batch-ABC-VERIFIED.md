# Batch A/B/C — delegated results re-verified (2026-12-10)

Same reviewer route as batch D (`auto`). Verdict: **the triage was mostly right, the two measurement tasks were not.**
Nothing from this batch was applied to `data/` before verification.

## A — failing-run triage: 2 of 3 usable, 1 misdiagnosed

| run | delegated | VERIFIED | evidence |
|---|---|---|---|
| 48575940811 `deploy-battleground-ftp` | AUTH/CREDENTIAL | **TRANSIENT FTP path (550), not credentials** | `findtorontoevents.ca FTP failed: 550 Can't change directory to findtorontoevents.ca/battleground: No such file or directory` — 550 is "file unavailable", NOT 530 "login incorrect". The SAME workflow succeeded 3 minutes later (48576653651, 15:09Z) with no config change, so the credential is fine and the chdir failed transiently. The delegated fix ("resolve duplicate .net FTP credential") would have chased the wrong thing. |
| 48573585478 `Deploy Rise of the Claw Dashboard` | DATA/EMPTY | **CONFIRMED** | `No artifacts named "github-pages" were found for this workflow run` (2 occurrences); failing step is `Deploy to GitHub Pages`, with `Verify deployment`/`Summary` skipped afterwards. Same log also shows `Error: State file not found: ...audit_dashboard/data/claudes_test_state.json` — a second symptom worth its own fix. |
| Secret Scan (M-043) | FLAKE, fix took effect | **CONFIRMED, better evidenced** | the delegated run id could not be located, but the workflow (`secret-scan-m043`, id 282024693) has **4 consecutive successes** on pull_request: 48588619526 (16:06Z), 48587393352 (16:01Z), 48587277549 (16:00Z), 48587165965 (16:00Z). #2054's allowlist shape fix is working. |

## B — pip cache audit: headline numbers do not reproduce

Recount from the 423 workflow files on `main`:

| metric | delegated | measured |
|---|---|---|
| workflows running `pip install` | 153 | **281** |
| with `cache: 'pip'` on setup-python | 24 | **91** |
| with `actions/cache` referencing pip | — | **85** |
| NO pip cache | 129 | **110** |

The 129/24 split is off by more than 2x in the denominator. The ranking is still directionally useful (heavy ML installs in
long jobs), but every count in the delegated table is wrong and must not be quoted. Corrected numbers filed on #1984, together
with the two definitions that produce 190 vs 110 depending on whether `actions/cache` counts.

## C — perf numbers: labels swapped, and the battleground claim is false

`alpha-engine-live` run 48547709881, per-step from `started_at`/`completed_at`:

| min | step |
|---|---|
| **33.0** | **Full cycle (validate + generate + tweak)** |
| **12.2** | **Full MySQL sync (all sources)** |
| 2.2 | Commit results |
| 2.0 | Run Prediction Market Agent Orchestrator |
| 1.8 | Run Kalshi signals |
| 0.7 | Install dependencies |

Delegated output declared `dominant_step = "Full MySQL sync"` while simultaneously assigning 33 min to "Full cycle" and 12.25
min to "Push Alpha Engine picks to Audit Trail". Measured reality: the push step is **0.0 min**, the sync is **12.2 min**, and
the dominant cost is the **full cycle at 33.0 min** (~60% of the run). Filed on #1931.

`deploy-battleground-ftp`: delegated said "~20 MB re-uploaded unconditionally, the SHA-256 manifest does not prevent
re-upload". **Both audited runs prove the opposite** — 48576653651 (schedule) and 48577399906 (push) each logged
`skipped 26 unchanged file(s)` on both hosts with **zero `Uploaded` lines**. The manifest skip works; do not "fix" it.

## What this says about the delegation route

Two batches, same route: batch D **2/8**, batch A **2/3 usable**, batch B **all counts wrong**, batch C **labels swapped and
one claim inverted**. Enumeration and file classification are fine. **Measurement and adjudication are not** — the failures are
systematic (source-echo, inherited ids, retries-as-failures, config-as-runtime), not random.
