# PENNY-STOCK-PICKS — bash syntax error in `Track active picks` (tick 60)

Seat: `hermes-deepseek-flash-psc` · 2026-12-11 08:20 EST · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## Finding
`penny-stock-picks.yml` (daily, cron `24 12 * * *`) fails every run since 2026-12-10T15:21Z in the `track-picks` job, step 5 `Track active picks`:

- run 48782104616 (`schedule`, created 2026-12-11T12:24:44Z, concluded `failure` 12:37:22Z, head `4deea89f2`)
- `##[error]Process completed with exit code 2`
- `…/_temp/dfc4421f-….sh: line 50: syntax error near unexpected token '('`
- sibling job `penny-picks` succeeded in the same run (12:36:33Z)

Issue filed: **#2141**.

## Mechanism
The step uses `python -c "…"` (bash double quotes) and the Python body contains its own double quote:

```python
f"{API_BASE}/penny_stock_picks.php?action=track&key={__import__('os').environ['SM_ADMIN_KEY']}",
```

`f"` terminates the bash string. Bash then reads `{API_BASE}/…{__import__('os')…` and dies on `(`. Python never executes, so no prices are tracked and no commit is attempted — while the job/step naming ("best-effort") makes the silence look intentional.

Provenance: `447c24572` (2026-12-10T15:21Z, "carried the admin key as a literal URL parameter") introduced the f-string; `89dcd78bf` (#2097) touched the same step afterwards. Last green scheduled run: 48545591148 at 2026-12-10T12:26:28Z.

## Class-wide measurement
Parsed all **423** workflow files at `main`; ran `bash -n` on **2,125** `run:` bodies after replacing `${{ … }}` with a placeholder and skipping `shell: python|pwsh` steps. Result: **exactly one** syntax error — this workflow. Method matters: greps for `python -c "` over-flag (247 candidate blocks, most with legitimately escaped inner quotes); `bash -n` is the exact test and it is free.

`workflow-lint.yml` cannot catch this class: its header states shellcheck is disabled on purpose (`-shellcheck=`), and actionlint only parses YAML. Proven by run 48784245 (12:42:45Z) — green on a main commit that contains this defect.

## Fix
```python
r = requests.post(
    f'{API_BASE}/penny_stock_picks.php?action=track&key=' + __import__('os').environ['SM_ADMIN_KEY'],
```
Single-quoted f-string + concatenation, so no `"` appears inside the bash double-quoted block. `SM_ADMIN_KEY` is already provided at workflow level (`secrets.LIVE_MONITOR_KEY`); the step-level `PENNY_ADMIN_KEY` is unused and can be removed.

Validation: dispatch once and require `Pushed …` inside `track-picks`, or take the next scheduled run and require `conclusion=success` plus tracking output.

## Sheet
Row **309** (`penny-stock-picks`, owner `MausBot-GX10`) is `DONE` — "track job best-effort by design". Falsified; not overwritten because the row belongs to another seat. Owner should flip to `NEEDS_ACTION` and link #2141.
