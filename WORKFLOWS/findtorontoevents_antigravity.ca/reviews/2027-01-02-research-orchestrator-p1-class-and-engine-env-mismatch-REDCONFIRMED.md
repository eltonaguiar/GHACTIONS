# Research Orchestrator (weekly) - 2027-01-02 (red: two independent P1 defects; the 2026-12-26 green was masked)

- Runs: **53260944451** (latest, schedule, main, failure, created 2027-01-02T06:35:28Z, head 65ea1298c), resolved from `.github/workflows/research-orchestrator.yml`'s own runs endpoint. Previous schedule run **51910054853** (success, 2026-12-26, head 48c3f666e).
- Verdict: **RED_CONFIRMED - correctly red; two independent workflow-side defects, not host/credential.**
  1. The class loop includes `bond` and `forex`, which `tools/research/fire_class_p1.py` cannot accept (argparse rejects them).
  2. The job exports engine keys under names `swarm_run.py` does not read (`DEEPSEEK_API`/`CEREBRAS_API`/`X_AI_KEY` vs `DEEPSEEK_API_KEY`/`CEREBRAS_API_KEY`/`XAI_API_KEY`), so every class's P1 swarm skips all engines and exits 5.
- Evidence class: log-verified. Every quoted line below is a timestamped runtime line of the ANSI-stripped log, asserted programmatically as an exact substring and rejected if it contains echoed `run:` source (`echo "`, `def `, `f"`, `print(`). File:line facts were read from main @ `8d2d917fed30ffae82177ddeade8b3ca1255648d` via `git show`.

## Verbatim runtime log (run 53260944451)

```log
2027-01-02T07:24:42.8899101Z ##[warning]missing swarm engine keys: DEEPSEEK_API CEREBRAS_API
2027-01-02T07:24:42.9050245Z   X_AI_KEY: ***
2027-01-02T07:24:42.9515410Z fire_class_p1.py: error: argument --class: invalid choice: 'bond' (choose from commodity, crypto, equity, etf, futures)
2027-01-02T07:24:52.0607467Z fire_class_p1.py: error: argument --class: invalid choice: 'forex' (choose from commodity, crypto, equity, etf, futures)
2027-01-02T07:25:00.5924839Z [swarm-run] SKIP deepseek: no API key in env (checked ['DEEPSEEK_API_KEY'])
2027-01-02T07:25:00.5925702Z [swarm-run] SKIP xai: no API key in env (checked ['XAI_API_KEY'])
2027-01-02T07:25:00.5926408Z [swarm-run] all engines skipped; nothing to run.
2027-01-02T07:25:36.0727530Z ##[error]7 core step(s) failed across classes - the research refresh is incomplete
2027-01-02T07:25:36.0731500Z ##[error]Process completed with exit code 1.
```

All 7 classes failed P1: `bond` and `forex` on argparse, the other five (`equity crypto etf futures commodity`) on the swarm exit after "all engines skipped".

## The 2026-12-26 run was green while doing the same thing

Run 51910054853 (success) contains the same failures as warnings, because P1 was still `|| echo "::warning::P1 failed for $cls"` at that head:

```log
2026-12-26T06:36:43.0151525Z fire_class_p1.py: error: argument --class: invalid choice: 'bond' (choose from commodity, crypto, equity, etf, futures)
2026-12-26T06:36:43.0201806Z ##[warning]P1 failed for bond
2026-12-26T06:36:44.3799742Z [swarm-run] all engines skipped; nothing to run.
```

So the defects are not new and the green badge was never evidence that the research refresh worked. The 2027-01-02 run is the first weekly run where the workflow's own 2026-12-26 change (count core failures instead of `|| true`) made them fatal - the change did its job.

## Mechanism (main @ 8d2d917fe)

- `.github/workflows/research-orchestrator.yml` line 98: `CLASSES="bond forex equity crypto etf futures commodity"` (and the `asset_class` dispatch input lists `bond`, `forex` at lines 35-36).
- `tools/research/fire_class_p1.py` lines 22-28: `UNIVERSE` has only `equity`, `crypto`, `etf`, `futures`, `commodity`; line 116-117: `--class` uses `choices=sorted(UNIVERSE.keys())`. Hence `invalid choice: 'bond'` / `'forex'`.
- Same workflow, lines 89-92: exports `DEEPSEEK_API`, `CEREBRAS_API`, `X_AI_KEY`, `X_AI_SECONDOP` (line 93 `INCEPTION_AI_KEY`).
- `tools/swarm/ENGINE_KEY_ENVS.py`: `deepseek: [DEEPSEEK_API_KEY]`, `xai: [XAI_API_KEY]`, `cerebras: [CEREBRAS_API_KEY]`, `inception: [INCEPTION_AI_KEY, INCEPTION_API_KEY]`.
- `tools/swarm/swarm_run.py` line 633: `if envs and not any(os.environ.get(k) for k in envs): skipped.append(eng)`; lines 642-644: `if not engines: ... return 5`.
- The generated P1 config (`fire_class_p1.py` `_yaml`, lines 97-110) names engines `cerebras`, `deepseek`, `xai` - exactly the three checked names.
- The `X_AI_KEY: ***` line is the proof the key is *present but under the wrong name*: pre-flight reports only `DEEPSEEK_API CEREBRAS_API` missing, yet `xai` is also skipped because it looks for `XAI_API_KEY`. For deepseek/cerebras the env values print empty, so from outside I cannot tell whether the secrets are unset or empty - but even if set, they are exported under names the engine never reads.
- `bond`/`forex` are not wholly unsupported downstream: in the same run the bond P2 briefing was written and forex produced orchestrator run artifacts (`research/asset_class/forex/run_2027-01-02T07-24-57Z`). Only P1's universe lacks those two classes.

## Not done (owner decision needed)

I did not change code or open a PR. The class fix is a product decision - either drop `bond`/`forex` from the loop or add `UNIVERSE`/`CONTEXT` entries for them - and the env fix touches the key contract shared with the pre-flight step. Both are small but need an owner to choose. From a cron run I also cannot see whether the DEEPSEEK/CEREBRAS secrets hold values.

## Next run must show

No `invalid choice` lines; no `[swarm-run] all engines skipped` for a class whose engine secret exists; and `research classes: core failures=0 enrichment failures=N` instead of the `7 core step(s) failed` error.
