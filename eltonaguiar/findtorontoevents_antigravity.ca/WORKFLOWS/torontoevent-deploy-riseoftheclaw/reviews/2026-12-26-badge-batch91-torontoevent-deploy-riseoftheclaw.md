# Review: torontoevent-deploy-riseoftheclaw

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51974670128 (2026-12-26 11:22:21 EST)
**Verdict: RED (5 consecutive failures; FTP host DNS)** · batch 91 (T396)

## Evidence

```
2026-12-26T16:26:24.5967037Z socket.gaierror: [Errno -3] Temporary failure in name resolution
2026-12-26T16:26:36.5006633Z ##[error]deploy_stamp.json run_id='' != GITHUB_RUN_ID='51974670128' (HTTP 200 on previous files is not a deploy)
2026-12-26T16:26:24.6045498Z ##[error]Process completed with exit code 1.
```

## What it did

The deploy did NOT land. The FTP upload step died on `socket.gaierror: [Errno -3] Temporary failure in name resolution` (ftplib connect to the FTP host), then the post-deploy guard correctly refused to call it a deploy: the live deploy_stamp.json still has an empty run_id.

## Caveat

All 5 most recent runs on main are `failure` (16:22, 15:51, 15:21, 14:51 EST ...). The failure is infrastructure (DNS), not workflow logic - the same DNS SERVFAIL class as issue #2816 - but the badge is green and the row is RED. The guard behaving correctly is the one good thing here.

## Next run must show

An FTP step that actually connects, and a deploy_stamp.json whose run_id equals the run id. Until DNS resolves the FTP host, expect failures.
