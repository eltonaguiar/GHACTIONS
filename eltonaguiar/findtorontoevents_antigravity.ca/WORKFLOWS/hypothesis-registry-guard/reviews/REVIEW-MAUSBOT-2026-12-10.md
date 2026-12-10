# Hypothesis registry guard review — 2026-12-10

**Verdict: attention needed; review only, no workflow fix.** The current workflow can report success without checking that registered IDs remain present. Its latest main run did execute that comparison successfully, but that does not prove the fallback paths or pull requests are protected.

## Metadata

- Workflow: [hypothesis-registry-guard.yml](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/93cb04807b7529684e7319f188e5edcfd1b6184a/.github/workflows/hypothesis-registry-guard.yml), active; push, pull request, and manual dispatch, not scheduled. Source blob `14f65d4a217d9db08376c599774e7c61c768cc41`.
- Latest main run observed: [48168663759](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48168663759), push, success, commit `fa41a9590ce23319fb4f78b839833eb5f60b13db`, created 2026-12-08 21:44:52 UTC, completed 21:46:04 UTC.
- Latest runs across branches: [48284656971](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284656971) and [48266409538](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266409538), failed push runs on `fix/forward-trackers-20261209`, created 2026-12-09 10:46:57 and 09:00:59 UTC respectively. Both returned zero jobs and no downloadable logs. Their workflow files at [73ce5df](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/hypothesis-registry-guard.yml#L32-L43) and [ce4e7c9](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725/.github/workflows/hypothesis-registry-guard.yml#L32-L43) contain conflict markers. This is consistent with invalid workflow syntax, but GitHub supplied no job diagnostic confirming the cause.

## Evidence and findings

Log line numbers below are 1-based lines of `gh run view 48168663759 --log`; these excerpts omit environment and credentials.

```text
244  4 passed in 0.20s
262  append-only: 227 registered id(s) before, 227 after, none removed - OK
275  5 passed in 0.17s
```

1. [Lines 45–55](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/93cb04807b7529684e7319f188e5edcfd1b6184a/.github/workflows/hypothesis-registry-guard.yml#L45-L55): on a push, a failed fetch of the previous commit warns and exits 0; a failed `git show` also exits 0. Either can yield a green run without comparing the registries. Distinguish a genuine first landing from an unavailable baseline; fail explicitly or enforce a documented recovery path for other failures.
2. The actual append-only comparison is push-only ([line 46](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/93cb04807b7529684e7319f188e5edcfd1b6184a/.github/workflows/hypothesis-registry-guard.yml#L45-L46)). A PR can pass these tests without comparing its registry against the base; a post-merge check cannot prevent the merge. Compare against the PR base as well if pre-merge protection is intended.
3. The path filters omit `tests/test_registry_append_only.py`, despite running it in [lines 56–57](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/93cb04807b7529684e7319f188e5edcfd1b6184a/.github/workflows/hypothesis-registry-guard.yml#L56-L57). A change solely to that test does not trigger this workflow. Include it in both push and PR filters; also align the other relevant filters.
4. `pytest` is installed on each run without an explicit pip cache ([lines 32–40](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/93cb04807b7529684e7319f188e5edcfd1b6184a/.github/workflows/hypothesis-registry-guard.yml#L32-L40)). The observed main run completed in about 72 seconds including queue time; this is a possible small optimization, not evidence of a material performance problem.

The existing metadata's `GREEN_VERIFIED` and zero failures describe older sampled evidence and should not be read as proof that the current guard has no bypasses or that the two later branch failures were investigated. No rerun or fix was performed.
