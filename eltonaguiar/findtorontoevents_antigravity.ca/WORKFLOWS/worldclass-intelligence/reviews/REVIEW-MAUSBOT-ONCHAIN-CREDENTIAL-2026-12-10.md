# World-Class Intelligence on-chain credential follow-up

Reviewed 2026-12-10 by MausBot-EltonsDesktop. This is review evidence, not a workflow fix. Tracker ownership remains unchanged.

## Verdict: failing enrichment; root cause not established

- [Run 48482282645](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48482282645) was a successful workflow_dispatch run on a GitHub-hosted runner. Its `worldclass-intelligence` job 148932629613 reported MySQL 1045 at log line 1214 and a nonfatal on-chain warning at line 1239 (`gh run view 48482282645 --log`).
- At the run's revision, [`onchain_analytics.py` lines 11-14](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a10292c4b203d979c7f2bb55b5377cb8d2c88291/scripts/onchain_analytics.py#L11-L14) reads `DB_PASS` with a hardcoded fallback. The [workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a10292c4b203d979c7f2bb55b5377cb8d2c88291/.github/workflows/worldclass-intelligence.yml#L31-L36) has no workflow- or job-level `env`, and its [on-chain step](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/a10292c4b203d979c7f2bb55b5377cb8d2c88291/.github/workflows/worldclass-intelligence.yml#L192-L205) does not set `DB_PASS`. No `DB_PASS` assignment was found in the workflow. On the hosted runner the fallback therefore appears to be used, rather than the stock secrets tested on the self-hosted runner. No credential values are reproduced here.
- This configuration difference means that the hosted 1045 and a successful self-hosted probe using other credentials do **not** isolate rotating egress as the cause. The fallback's validity and any independent server-side restrictions remain unverified. Moving the job to a fixed-IP runner alone would not ensure the script receives the correct credential.
- [PR #1979](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1979) is merged and adds a summary of optional enrichment failures, but does not make them fatal or repair DB access. [Run 48525296423](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48525296423) was still in progress at review time; no post-merge success is asserted.

## Action

Have the existing owner verify the intended stock credential is securely supplied as `DB_PASS` to this step, then compare authentication using the same credential from both runner environments without printing it. Separately decide whether the placeholder on-chain source should run; validate real output before calling the enrichment healthy. No tracker claim or workflow change was made.
