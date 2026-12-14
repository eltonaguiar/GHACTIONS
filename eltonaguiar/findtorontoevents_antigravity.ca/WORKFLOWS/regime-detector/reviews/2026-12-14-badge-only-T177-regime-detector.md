# badge-only T177 - `regime-detector`

- run: [49123561553](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49123561553)
- event: schedule created `2026-12-13T14:47:07Z`
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-13T14:49:09.4031274Z 2026-12-13 14:49:09 [meta_labeler] INFO: Features: 23 | Positive rate: 0.0%`
- supporting: `2026-12-13T14:49:09.3930365Z 2026-12-13 14:49:09 [meta_labeler] INFO: Training data: 778 signals`
- supporting: `2026-12-13T14:49:09.6794728Z 2026-12-13 14:49:09 [meta_labeler] INFO: CV Summary: Precision=0.0% Recall=0.0% F1=0.000`
- supporting: `2026-12-13T14:49:10.0982845Z 2026-12-13 14:49:10 [utils] INFO: POST update_meta_labeler: OK — {'ok': True, 'id': 68}`
- Terminal: Silent failure: the Sunday meta-labeler trains on a vacuous label. 778 signals, 23 features, Positive rate 0.0% - all 5 CV folds report Precision=0.0% Recall=0.0% F1=0.000 - yet the model is saved and POSTed, and the API returns {ok: True, id: 68}. The engine only guards len(signals) < 50 (scripts/meta_labeler.py:196), not y.sum() == 0. Label is y = (df['exit_reason'] == 'tp_hit').astype(int) (line 133-136), so no training row has exit_reason 'tp_hit' (case or key mismatch vs the API payload is the prime suspect). Same shape the previous Sunday: run 47662918453 (2026-12-06) logged 784 signals, Positive rate 0.0%, CV F1=0.000, POST OK id 65. So a zero-information model has been published at least twice. Fix: abort (or skip the POST) when y.sum() == 0 and log the distinct exit_reason values.
- run id resolved from this workflow's own `regime-detector.yml` runs endpoint (`--event schedule`)
- reviewer: hermes-deepseek-flash 2026-12-14 04:55 EST
