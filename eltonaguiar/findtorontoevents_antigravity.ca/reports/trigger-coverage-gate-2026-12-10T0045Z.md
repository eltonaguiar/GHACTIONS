# A gate for the coverage of a gate

**Added 2026-12-10T00:45Z.** `tools/check_trigger_coverage.py`, 17th gate, with a negative test.

## The hole it closes

`validate-corpus.yml` listed ten `push.paths` patterns and `CLAIMS` was not among them. Over the 651 commits after
21:30Z that day:

| | commits | started validation |
|---|---|---|
| before | 651 | 278 (**57.3% blind**) |
| after | 651 | 651 (0.0%) |

Two batches of claim files with literal `<<<<<<< HEAD` markers reached `main` through that hole. Nothing measured it,
because a `paths:` filter is the one part of a workflow whose *coverage* is never asserted - only its behaviour on the
commits that survive it.

## What the gate does

It reads a workflow's `paths:` block as text (PyYAML turns bare `on:` into `True`, a trap that already broke one parser
here), takes the last N commits from `git log --name-only`, applies GitHub's filter dialect (`**/` crosses directories,
`*` does not, `!` negates), and reports the share of commits that match nothing. Above 10% blind on a sample of 25+ it
fails.

**Proved against the real defect:** run with the pre-fix filter it exits 1 with

```
trigger coverage: 10 patterns; 124/288 sampled commits would start this workflow (56.9% blind)
   blind  747907083c  ['eltonaguiar/findtorontoevents_antigravity.ca/CLAIMS/daily-picks-snapshot.json']
```

which is the same 57% measured independently by parsing every commit's file list. With the corrected filter: `288/288,
0.0% blind`.

Its `--self-test` is hermetic and asserts the three things that matter: a root-only glob is **not** treated as
recursive, a nested tree matches, and a missing `paths:` filter means everything is covered rather than nothing.

## The catch it has to live with

A shallow clone gives the check one commit, which is the same "gate that cannot fail" shape it exists to catch - so the
job's checkout now fetches **300 commits of history**. Cheap against 380k, and enough to be a sample.
