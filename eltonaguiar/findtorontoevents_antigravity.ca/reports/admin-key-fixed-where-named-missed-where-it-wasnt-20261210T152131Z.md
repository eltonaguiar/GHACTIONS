# The admin key was fixed where it was named, and missed where it wasn't

**Measured 2026-12-10T15:21:31Z**, after merging #2064.

## What #2064 did, verified on `main`

The four files that used `SM_ADMIN_KEY: <literal>` now carry **0** literals and **27** `secrets.SM_ADMIN_KEY` references:

| file | literals | secret refs |
|---|---|---|
| `.github/workflows/worldclass-pipeline.yml` | 0 | 14 |
| `.github/workflows/worldclass-intelligence.yml` | 0 | 10 |
| `.github/workflows/regime-detector.yml` | 0 | 3 |
| `scripts/config.py` | 0 | 0 (warns when unset) |

## What it missed: the same key as a query parameter

Searching for the *variable name* finds the env assignments. It does not find the URLs — and the key was in them too:

```
.../live-monitor/api/live_prices.php?action=fetch&key=<literal>
.../findcryptopairs/api/meme_scanner.php?action=scan&key=<literal>
```

**48 occurrences across 10 workflows**, in two distinct values (the admin key **35×**, a scanner key **3×**), plus 2 step-level
`PENNY_ADMIN_KEY` env literals and **2 inside embedded Python** — one f-string, one plain string, where shell `$VAR` expansion
never applies.

| file | occurrences |
|---|---|
| `sports-betting-refresh.yml` | 16 |
| `live-monitor-refresh.yml` | 8 |
| `smart-money-tracker.yml` | 6 |
| `sec-edgar-fetch.yml` | 4 |
| `meme-scanner.yml` | 4 |
| `meme-scanner-v2.yml` | 3 |
| `penny-stock-picks.yml` | 3 |
| `spike-scanner.yml` | 2 |
| `daily-picks-snapshot.yml` | 1 |
| `goldmine-tracker.yml` | 1 |

So **#2064 fixed roughly a third of the exposure and the fix looked complete**, because the ratchet's baseline is organised by
`(file, kind, name)` and the URL hits are `kind: url, name: key` — a different row from `kind: env, name: SM_ADMIN_KEY`. A
baseline can be internally consistent and still describe only part of a leaked credential.

## PR #2071

**One workflow-level `env:` per file** — `SM_ADMIN_KEY`, plus `MEME_SCAN_KEY: ${{ secrets.MEME_SCAN_KEY || secrets.SM_ADMIN_KEY }}`
where the scanner key is used. Workflow-level env is inherited by every step, so **48 edits become 10 insertions** and every
`run:` block sees the variable.

- Shell URLs: `key=$SM_ADMIN_KEY` / `key=$MEME_SCAN_KEY`.
- Embedded Python: `os.environ['SM_ADMIN_KEY']` (f-string) and `os.environ.get('MEME_SCAN_KEY') or os.environ['SM_ADMIN_KEY']`.
- `PENNY_ADMIN_KEY: <literal>` → `${{ secrets.SM_ADMIN_KEY }}`.

Verified per file: literal count **48 → 0**, `yaml.safe_load` passes, `on:` and `jobs:` names unchanged, `env:` sits between them,
and both embedded-Python expressions compile.

## Still not remediation

The value is in public git history in **73 places now fixed but still readable in the log**. These PRs stop further exposure and
turn the key into an explicit secret reference. **Until `SM_ADMIN_KEY` is rotated server-side — and `MEME_SCAN_KEY` created if
that scanner needs a distinct value — anyone who read this repo holds a working admin key.** Two merged fixes and one open PR
are not a rotation, and the corpus should not let that sentence blur.

## Ratchet consequence

`tools/check_literal_secrets.py` will report that 10 baseline entries are "no longer present". That warning is **correct**: the
entries are stale because the literals are gone. Deliberately not bundled into this PR — the deletion should follow a full scan
(`--tighten`), so the warning stays visible until someone confirms the counts rather than assuming them.
