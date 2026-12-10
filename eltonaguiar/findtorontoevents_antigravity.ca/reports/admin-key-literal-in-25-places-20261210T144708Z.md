# The admin key is hardcoded in 25 places in a public repo — PR #2064 removes it, rotation still required

**Found 2026-12-10T14:47:08Z while auditing non-scheduled workflow env blocks.**

## Where it is

| file | occurrences | shape |
|---|---|---|
| `.github/workflows/worldclass-pipeline.yml` | **14** | `SM_ADMIN_KEY: <literal>` in step `env:` |
| `.github/workflows/worldclass-intelligence.yml` | **10** | 8 step `env:` + **2 embedded inside curl URLs** (`...&key=<literal>`) |
| `.github/workflows/regime-detector.yml` | **3** | `${{ secrets.SM_ADMIN_KEY || '<literal>' }}` |
| `scripts/config.py` | 1 | `os.environ.get('SM_ADMIN_KEY', '<literal>')` |

**25 literal occurrences of a live admin key, in a public repository.** The two curl cases are the worst shape: the key is in the
URL string, so it appears both in the workflow file and in any log line that echoes the command. The `secrets.X || '<literal>'`
form is the second worst — it means the published default is used *whenever the secret is unset*, which is the opposite of a
fallback, and it keeps the literal in the tree even after the secret exists.

## What PR #2064 changes

- All 25 occurrences become `${{ secrets.SM_ADMIN_KEY }}`.
- The two curl steps gain an `env:` block **and a guard**: when the secret is empty they print `::warning::` and `exit 0` rather
  than calling the API with `key=` — an empty key produces a 401 that reads like a permissions bug, not a missing secret.
- `scripts/config.py` no longer defaults to the literal; it warns to stderr when `SM_ADMIN_KEY` is unset, so an unset key fails
  loudly (auth rejected) instead of silently authenticating with a published password.

Verified before opening: all three workflows re-parse as YAML, `config.py` compiles, and a grep for the literal across the four
files returns **0**.

## What this does NOT fix

**The key must be rotated.** It has been in public git history since it was written; removing it from the tree stops further
exposure but does not undo it. Anyone who read the repo — or any log that echoed those curl URLs — holds a working admin key
until the server-side value changes. Removing the literal without rotating is tidying, not remediation, and saying "fixed" at
that point would be the kind of claim this corpus exists to reject.

## Why this class was missed until now

The corpus reviews `.github/workflows/*` for *behaviour* (does the job run, does the step's output reach a consumer) and for
literal secrets with a ratchet (`tools/check_literal_secrets.py` + `fixes/literal_secrets_baseline.json`). The ratchet's baseline
mentions three `worldclass` paths, so the hits were **known and baselined** rather than fixed — a baseline that records a live
credential is a decision to keep it. That is worth stating plainly: **a ratchet that admits a secret is not protecting the
secret.**
