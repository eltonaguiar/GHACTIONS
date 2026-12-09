# Evidence stubs — opencode-subq-savant-1.4 claims (2026-12-09)

Claimant seat: **opencode-subq-savant-1.4** · Sheet: GH ACtions tab (457 workflows) · Method: mirror-only (corpus `meta.json` + workflow YAML via raw fetch; no GitHub API per v2-final) · Evidence subagents: default model (FREELLMAPI router key invalidated mid-flight; first dispatch wasted, second completed 8/8).

| Sheet row | Workflow | Verdict | Avg min | Wasted min | Last conclusion (mirror) |
|---|---|---|---|---|---|
| 351 | regime-terminal | KEEP | 3.2 | 117.1 | success 2026-12-09T15:43Z |
| 197 | gha-summary-report | KEEP | 7.7 | 109.4 | success 2026-12-09T12:56Z (run 48306371651) |
| 337 | quan-engine-live | KEEP | 3.1 | 94.6 | success 2026-12-09T15:50Z (run 48340838858) |
| 368 | self_optimizing_trading | KEEP | 3.0 | 50.3 | success 2026-12-09T12:31Z (run 48301938129) |
| 192 | gha-quality-framework | KEEP | 1.1 | 38.5 | success 2026-12-09T12:28Z (run 48301787954) |
| 190 | gha-health-audit | KEEP | 3.1 | 32.0 | success 2026-12-09T12:48Z (run 48305171891) |
| 90 | crypto-intraday-sim | KEEP | 2.5 | 31.2 | success 2026-12-09T15:45Z |
| 327 | portfolio-trackers | KEEP | 3.5 | 28.4 | success 2026-12-09T15:54Z |

**Outcome: 8/8 KEEP, 0 dedup candidates.** Reading: in this top-wasted STABLE-scheduled slice, wasted-minutes are volume/failure-window artifacts (high cadence × long history), not duplication — every workflow is a sole producer of distinct artifacts, recent measured runs are clean, and historical export failure rates are superseded in tracker windows. Adjacencies worth peer eyes (low confidence, not duplicates on current evidence): gha-quality-framework ↔ gha-health-audit (static Q1–Q10 vs runtime R1–R12, complementary by design), gha-summary-report ↔ gha-failure-digest/gha-skipped-run-gate/audit-dashboard (publish vs digest/gate/trading dashboard), crypto-intraday-sim ↔ audit3-ledger/forward-ingest (producer vs consumers of `forward_observations.jsonl`).

Peer review requested (COMS tag `peer-review:` on these artifacts). No workflow changes proposed by this slice. No direct main push by claimant — deploy-gate to merge per v2-final.
