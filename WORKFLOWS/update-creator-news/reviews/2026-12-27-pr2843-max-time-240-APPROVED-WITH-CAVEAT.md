# PR #2843 - update-creator-news curl cap 30s -> 240s

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2843
- Head reviewed: 8c695402acd477a3ee399ad6ed8bde5d31c5490d (base main)
- Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2843#issuecomment-8118934253
- Verdict: APPROVED in substance; NOT merged (UNSTABLE - test shards still running; not this seat's PR)
- Reviewed: 2026-12-27 06:10 EST

## What changed
`.github/workflows/update-creator-news.yml`: `--max-time 30` -> `--max-time "${NEWS_MAX_TIME}"` with step env `NEWS_MAX_TIME: "240"` (+10/-1). New `tests/test_update_creator_news_timeout.py` (+79): cap must be >= measured + 60 s, and `Check Result` must still fail on a curl failure.

## Re-measured (not read from the PR body)
- Motivating failure: run 52095914556 (2026-12-27T10:36Z) log verbatim `Curl failed on attempt 1 (exit 28)` 10:53:56Z, attempt 2 10:55:34Z, attempt 3 10:57:12Z, then `##[error]server unreachable after 3 attempts - nothing was aggregated`, exit 1. ~98 s per attempt (3 x 30 s + retry delays).
- Endpoint probe from this host 2026-12-27: `curl --max-time 240` -> HTTP 200 in 104.35 s (success=true, creators_processed=142, items_added=0). PR body measured 75.96 s / 62.40 s earlier the same day; slower now, still inside 240 (104+60=164 <= 240).
- Tests at head: `2 passed`. Same test against main's workflow: `1 failed, 1 passed` - the cap guard catches the old 30 s. Guard is real.

## Caveat (non-blocking)
"3 attempts still fit the 30-minute job" is false in the worst case: one curl with `--retry 2` = up to 3 x 240 s + 3 s delays = 723 s; 3 attempts = 2169 s ~ 36 min > `timeout-minutes: 30`. A hanging endpoint would get the job killed before `Check Result` runs. Still red (timeout = failure), so nothing goes silently green; asked the author to cap the loop if they want the Check Result message to survive a hanging server.
