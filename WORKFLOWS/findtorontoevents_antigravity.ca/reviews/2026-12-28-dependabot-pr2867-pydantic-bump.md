**VERDICT: APPROVE (merge) - LOW risk, no test regression measured**

PR #2867 `deps(pip): bump pydantic from 2.5.0 to 2.14.4` (dependabot, head b25268cd7b).
Diff: 4 requirements files, +4/-4, no code change - `trading_system/requirements.txt` `pydantic==2.5.0 -> ==2.14.4`
(paired with `pydantic-settings==2.1.0`), and `>=` floors raised in `predictions/requirements.txt`,
`requirements-worldclass.txt`, `tools/requirements-hf-validation.txt`.

**Why the green badge alone was not accepted**
Checks on the PR: `guard` SUCCESS, `Gitleaks PR diff scan` SUCCESS, `Gitleaks tree + recent commits scan` SKIPPED.
Dependabot PRs run no tests here, so CI says nothing about compatibility.

**Independent measurement (main @ fdc636f3e0a, Python 3.11.15, clean uv venv)**
- No v1-era API anywhere: `git grep -E '@validator|parse_obj|parse_raw|pydantic\.BaseSettings|GenericModel' -- '*.py'`
  -> 0 hits. Consumers use v2 API (`ConfigDict`, `model_validator`, `field_validator`) in
  `audit_trail/pick_schema.py`, `tools/hf_pick_contracts.py`, `tools/research/signal_spec.py`.
- `pydantic_settings` / `BaseSettings` imported nowhere (`git grep -E 'pydantic_settings|BaseSettings' -- '*.py'`
  -> none), so the `pydantic-settings==2.1.0` pairing carries no runtime risk.
- Ran the repo's pydantic-dependent tests (3 modules + `tests/test_pick_schema.py`,
  `tests/test_hf_pick_contracts.py`, `tests/test_signal_spec.py`):
  - `pydantic==2.5.0` + `pydantic-settings==2.1.0`: `20 passed in 0.33s`
  - `pydantic==2.14.4` + `pydantic-settings==2.1.0`: `20 passed in 0.33s`
- Deprecated-but-working: `class Config` with `json_encoders` (`trading_system/core.py` `Tick`/`Signal`/`Order`)
  behaves identically on 2.14.4 and emits `PydanticDeprecatedSince20` (deprecated since V2.0, removal in V3.0).
  Migrate to `ConfigDict` before pydantic v3 - not a blocker for this bump.
- Bonus: `pydantic==2.5.0` cannot install on Python 3.14 (`pydantic-core 2.14.1` has no cp314 wheel and the
  source build fails on `ForwardRef._evaluate`); 2.14.4 installs cleanly. The bump removes an install hazard.

**Decision basis:** measured no regression across the repo's pydantic tests; all pins are floors except the
unused trading_system pin. Merge is the owner's call; no merge performed by this seat.
