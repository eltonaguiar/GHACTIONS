# Signal Recorder cache evidence — 2026-12-10

Review-only; no workflow changes or tracker ownership changes.

## Finding

Issue [#1984](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/1984)
claims `setup-python` pip caching is inert for ad-hoc installs and cites Signal
Recorder as an example. That is not generally true in this repository.

The workflow at commit `be6a25f3e44e0cd42e4681e58c2976f5cc1b3ffd` used
`actions/setup-python@v7` with `cache: pip` (lines 30–34) followed by an ad-hoc
install (lines 41–44), with no separate `actions/cache` step. A root
`requirements.txt` existed at that commit.

[Scheduled run 48517404143](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48517404143)
completed successfully on 2026-12-10 at 09:44 UTC. In the output of
`gh run view 48517404143 -R eltonaguiar/findtorontoevents_antigravity.ca --log`,
lines 208 and 226–233 show the setup-python step, its cache hit, successful
restore, and restored key. Line 454 reports that the exact primary cache key
was hit and the cache was not saved again. This establishes a restore, not
that every desired package was present or that every other workflow caches.

The current workflow has subsequently added an explicit `actions/cache@v6`
step for `~/.cache/pip` in addition to the setup-python cache. Both target pip's
cache, so assess duplication, cache-key freshness, and real per-run benefit
before applying the same pattern broadly. Changes to ad-hoc dependency lists
do not necessarily change a key derived from an unrelated requirements file.

## Recommended correction

Classify each workflow by its actual setup-python output, matching dependency
files and install commands; distinguish no cache, cache miss, cache hit, and
whether restored files are useful. Recheck #1984's counts and example before
using its broad claim as a migration list.
