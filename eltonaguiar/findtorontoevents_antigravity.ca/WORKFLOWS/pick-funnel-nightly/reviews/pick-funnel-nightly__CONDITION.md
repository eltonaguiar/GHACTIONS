# pick-funnel-nightly - CONDITION (schedule) - VERIFIED OFFLINE

Repo: eltonaguiar/findtorontoevents_antigravity.ca

## YAML facts (verified)
Source: `C:\Users\zerou\AppData\Local\Temp\opencode\gha-review\.github\workflows\pick-funnel-nightly.yml` (128 lines)
- cron daily '36 4 * * *' (L5), workflow_dispatch (L6); concurrency `pick-funnel-nightly`, `cancel-in-progress: false` (L11-13).
- `timeout-minutes: 25` (L18), ubuntu-latest, setup-python no cache, coe=1 verified (L57).
- Masking surface verified: soft-fail `|| echo "::warning::..."` on extract_funnel (L44), top_edges (L49), recency summaries (L54), dashboard fetch (L66), nav matrix (L71), strategy IC (L82), FTP upload (L128), plus coe on Run swarm verdict (L56-60). Downstream Commit (L84) + FTP (L118) still publish. L91-112 comments show prior masked-failure #7 and safe_push rationale.
- Cross-check `deep_dive_joined_2026-12-09.csv`: runs=8, failure_pct=0.0, avg=2.0m, max_timeout=25, coe=1, GREEN_VERIFIED. Prior sweep tag: timeout:1/8.

## Run evidence
UNVERIFIED live: `gh api rate_limit` 2026-12-09T10:22Z remaining=0 (reset 10:44Z); no runs/logs fetched this pass. Offline proxies only (CSV above).

## Classification: HARDEN (unchanged; rationale is masking, not timeout)
25m vs 2.0m avg needs no timeout work. Widest masking surface in batch: core outputs (funnel/edges/recency/nav/IC) can each fail-soft and the run still commits+FTPs partial JSON green, indistinguishable from complete output.

## Draft fix
- Convert core soft-fails (extract/top_edges/nav/IC) to counted warnings + verdict step failing when any core output file is empty/missing; keep coe only on swarm verdict.
- Post-reset: latest schedule/main log (ignore push phantom) grep <=5 lines for soft-fail/warning + coe step outcome.
