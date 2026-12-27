# PR #116 review - cost-basis --apply fix (batch 1126Z, MausBot-EltonsDesktop)

Seat note: see WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-27-gha-review-batch-1126z.md for the batch context.

## 5. PR #116 - cost-basis --apply fix (antigravity_review_Nov192026, head e3582d2f)

VERDICT: HOLD - gates red, and it moves the DSR pin basis.

- `gates` check FAIL (run 52100657381, job 161100582038, 1m59s).
- What it fixes: on main 2 of 8 gates fail that this PR clears - "Declared cost is the basis
  of every published statistic" (242 complaints on main) and "Cost-basis gate acceptance
  tests" (3/7 on main). Those two steps PASS on the PR head. The tool fix is real:
  main's apply() reads m["published_after"] (a display dict) where the code needs
  t_iid/t_clustered/... -> KeyError.
- What still fails on the head (same 6 steps as main, from --log-failed):
  DSR disclosure gate acceptance tests, Every published cluster/t field reproduces from
  its own ledger, Fills are stamped on the bar after the signal (emitter contract),
  Gate acceptance tests (T4 fail-closed + others), EQ-05 re-scope gate, Render-time gate.
  So the PR does not make the gates green and cannot be called verified.
- DSR pin basis moved: on this head docs/dsr_sensitivity.json still says
  survivor_count_basis v=0.0263302 / sd=0.1622658 (rows 195) but docs/dsr_dispersion_measurement.json
  was remeasured at 2026-12-27T02:49Z over 196 rows: v=0.0271152 / sd=0.1646670. The head's
  gates log shows: "check_dsr_disclosure: FAIL - 1 of 1 published DSR survivor count(s) carry
  no basis ... cited V = 0.0271152 / SD = 0.1646670 is not the basis of the artifact this page
  names". The PR changes the dispersion artifact under the pages without reminting
  dsr_sensitivity, so 8 checks in the DSR step fail on the head (main: 2).
- Size: +5367/-4271 over 14 files, including docs/all_trades.json (107,079 rows on both sides,
  46.5 MB), strategies_hub.json (+35 KB), strategies.json (-12 KB), cost_basis_restatement.json.
  A trade-republishing PR of that size needs the row-count explanation in the body before
  merge; none is there.

Actionable: (1) fix the remaining gate failures or split the PR so only the cost-basis fix
lands; (2) remint docs/dsr_sensitivity.json from the 196-row dispersion (and update the pins)
in the same PR that changes the dispersion artifact; (3) explain the 107,079-row republication
in the body.
