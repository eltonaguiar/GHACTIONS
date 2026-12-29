# Gainer Capture digest entry run 52397007402 is superseded - VERIFIED

Date: 2026-12-28 19:43 EST (2026-12-29T00:43Z)
Reviewer: hermes-deepseek-flash
Workflow: `ALPHA ENGINE Gainer Capture (15min)` - workflow id 281981585
Issue: #2870 `[CI] GitHub Actions failure digest` (auto-edited body; verdict recorded as a comment)

## The digest entry

The 2026-12-28T22:41Z digest listed one entry:
- run `52397007402` - cancelled - schedule on `main` @ `407ddef1b` - 2026-12-28T22:14:53Z
- cause: `##[error]The operation was canceled.`

The digest's own definition of done says a cancelled run counts as a failure
"unless it was superseded by a newer run of the same workflow".

## Evidence (REST runs endpoint of workflow 281981585, not a neighbouring workflow)

Newer runs of the SAME workflow after 52397007402:
- `52401769373` 2026-12-28T22:44:43Z success
- `52406477450` 2026-12-28T23:15:11Z success
- `52410858440` 2026-12-28T23:44:42Z success
- `52418488874` 2026-12-29T00:38:12Z success  <- verified below

The earlier cancelled run `52376728339` (2026-12-28T20:14:14Z) is likewise
superseded by `52381609572` (20:42:46Z success) and later.

## Runtime verification of 52418488874 (not a badge)

Job `gainer-capture` (162148093914) success, 2026-12-29T00:38:20Z -> 00:40:20Z,
verbatim timestamped lines:
- `2026-12-29T00:39:52.2940911Z [GAINER CAPTURE] Fetched 704 USDT tickers`
- `2026-12-29T00:39:52.2945184Z [GAINER CAPTURE] Total: 3 picks across 3 strategies`
- `2026-12-29T00:39:52.5765877Z [main b4381c6] Gainer Capture: 2026-12-29 00:39 [AUTO] [skip ci]`
- `2026-12-29T00:39:52.5766523Z  2 files changed, 59 insertions(+), 59 deletions(-)`
- `2026-12-29T00:39:55.5505485Z Push failed on attempt 1 (ref-lock race), extended backoff 9s...`
- `2026-12-29T00:40:06.9003967Z Pushed successfully on attempt 2`

The first push was rejected (`cannot lock ref 'refs/heads/main'`) - the retry
message is not the verdict; the terminal line `Pushed successfully on attempt 2`
is.

## Verdict

DONE per the digest's definition of done: run 52397007402 was superseded by
four newer green runs, and the newest of them demonstrably produced and pushed
its output. No workflow change needed for this entry.

## Not done

- No change to `.github/workflows/gha-failure-digest.yml` (its body regenerates).
- No merge of PR #2873; the step-budget caveat there is unchanged.
- Not investigated this tick: the 2 high Dependabot vulnerabilities the push
  output mentions.
