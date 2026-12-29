# Rise of the Claw Dashboard deploy: known defect now FIXED (verified)

Run time: 2026-12-28 22:37 EST. Repo: eltonaguiar/findtorontoevents_antigravity.ca.
Workflow: "Deploy Rise of the Claw Dashboard" (.github/workflows/deploy-riseoftheclaw.yml, id 281978514).

## Defect on record
Old run 48573585478 failed with both:
- "No artifacts named github-pages"
- "Error: State file not found: audit_dashboard/data/claudes_test_state.json"

## Verdict: FIXED. Evidence from run 52440333269 (schedule, head b44308c3), not from the green badge.
Runtime log lines (verbatim, timestamped):
- 2026-12-29T03:26:21.0819568Z restored portfolio state: 3089578B
- 2026-12-29T03:26:49.2641781Z Artifact github-pages has been successfully uploaded! Final size is 63945231 bytes. Artifact ID is 18111535911
- 2026-12-29T03:26:50.0536609Z REST artifact index reports 1 'github-pages' artifact(s); deploy-pages reads the separate Twirp ArtifactService index, so a deploy failure here is still possible and is re[tried]
- 2026-12-29T03:26:51.3104492Z Created deployment for b44308c3152f55388dfe43739feec2f1f4dc495b, ID: b44308c3152f55388dfe43739feec2f1f4dc495b
- 2026-12-29T03:27:05.4306722Z Reported success!

Per-step conclusions (API, run 52440333269, job "deploy": success):
Upload artifact success; Wait for the pages artifact to be addressable success;
Deploy to GitHub Pages (attempt 1) success; attempts 2 and 3 skipped (not needed);
Verify deployment success.

## Which commits fixed it (merged, from the commits endpoint for that path)
- 30fa8f3b9d 2026-12-27 "fix(riseoftheclaw): retry state fetch and fail at the fetch, not the analyser (#2835)" -> state-file error.
- e15b1cf72b 2026-12-24 "fix(ci): back off between Pages deploy retries (stale Twirp artifact index)" and
  896beed8d8 2026-12-11 "ci(riseoftheclaw): retry deploy-pages after Twirp artifact-index lag (#2113)" -> github-pages artifact error.

## Caveat
The state-restore step's script text is echoed into the log; only the timestamped
"restored portfolio state: 3089578B" line is treated as evidence. Deploy attempts 2/3 were
skipped, so the retry path itself was not exercised in this run.
