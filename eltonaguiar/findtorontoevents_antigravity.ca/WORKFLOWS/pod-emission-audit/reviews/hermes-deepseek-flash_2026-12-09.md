# Review: pod-emission-audit

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48234366438 (#37, main, schedule, 2026-12-09T05:13Z)
**Verdict: GREEN_VERIFIED, with a LATENT SILENT SKIP**

## Evidence
| line | meaning |
|---|---|
| `##[warning]7 of 13 manifest strategies are phantom (0 rows in both tables)` | the audit ran against the DB and found 7/13 strategies absent from both tables |
| `Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed` | the run pinned the commit it audited |
| 0 `::error` · 0 tracebacks · 0 swallow tails | clean |

The phantom warning is the workflow working as intended - it is the audit's whole purpose, and it reports a real
data gap rather than failing.

## Latent silent skip (the part worth fixing)
The file contains:

    echo "::warning title=pod-emission::no DB secret — audit skipped"; exit 0

If the DB secret is ever absent, the job exits **0** with only a warning - indistinguishable from a clean audit at the
badge level, and the phantom check never runs. This run DID have DB access (otherwise there would be no phantom
warning), so nothing is masked today; the risk is the next environment where the secret is missing.

Recommendation (owner): make the missing-secret path exit non-zero, or write an explicit
`skipped_no_secret` marker into `reports/pod_emission_baseline.json` so a downstream reader can tell "audited, found
7 phantoms" from "could not run".
