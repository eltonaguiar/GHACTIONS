# Conflict Marker Check: follow-up review, 2026-12-10

Review only; no workflow fix was made. The workflow was active when checked.

## Verdict: actionable gaps

The recursive path-filter fix in the [earlier review](https://github.com/eltonaguiar/GHACTIONS/blob/main/eltonaguiar/findtorontoevents_antigravity.ca/WORKFLOWS/conflict-marker-check/reviews/REVIEW-EVIDENCE-2026-12-09T2350Z.md) is present. The latest completed main-branch run actually scanned and reported a clean result. That does not establish that all possible changes trigger the scan or that scan errors fail the job.

1. The scan inspects tracked files of all types, but the push and PR filters only include seven extensions. A change solely to a tracked `.ts`, `.sh`, `.txt`, or other unlisted file outside `docs/` does not trigger this workflow, even if it contains conflict markers. See [workflow at the run commit, lines 15-49 and 75-84](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/48e83bd22826682c3cee2524cd842f240095d72c/.github/workflows/conflict-marker-check.yml#L15-L49). Remove or align the filters with the actual scan scope, and test a change containing markers in an unlisted extension. Account for the intended `docs/**` exclusion and CI load.
2. `git grep` is the condition of an `if`; `set -e` does not abort on a failing condition. Both no-match and operational error take the same path to the OK message ([lines 75-89](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/48e83bd22826682c3cee2524cd842f240095d72c/.github/workflows/conflict-marker-check.yml#L75-L89)). A local reproduction with `git -C /dev/null grep ...` produced an error exit but still printed the same OK line using the workflow's conditional structure. Capture the grep status explicitly: treat 0 as conflict, 1 as no match, and other values as errors; test all three paths.

## Run metadata and redacted log excerpt

- [Run 48466648837, job 148880258603](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48466648837/job/148880258603): push on main at `48e83bd22826682c3cee2524cd842f240095d72c`; created 2026-12-10 03:44:26 UTC, job 03:44:45-03:45:03 UTC, conclusion success. A newer run 48467090632 was in progress at 03:47:54 UTC and was not assessed.
- `gh run view --log` output line numbers (line numbers refer to the full command output, not GitHub's web viewer):

```text
195 Updating files: 100% (53451/53451)
207 if git grep -nE '^(<<<<<<< |=======$|>>>>>>> )' -- \
218 Scanning tracked files for unresolved merge markers...
219 OK - no conflict markers in tracked files.
```

Checkout was shallow; no cache is configured or needed by this grep-only job. Checkout took about 14 seconds in this run; the scan took about one second. The evidence metadata's last completed run and green-only verdict predate this follow-up.

## Suggested validation

Add negative/positive canaries for an unlisted-extension-only change and for grep status 0, 1, and >1; verify the workflow is triggered and produces the appropriate failure/success. Reassess required-check behavior for filtered PRs before changing branch protection.
