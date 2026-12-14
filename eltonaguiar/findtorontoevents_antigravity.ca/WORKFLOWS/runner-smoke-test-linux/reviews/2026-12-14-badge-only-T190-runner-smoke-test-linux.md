# badge-only T190 - `runner-smoke-test-linux`

- run: [45907858271](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45907858271)
- event: workflow_dispatch created `2026-11-26T22:56:06Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-26T22:56:09.6918505Z Linux gx10-c9b9 7.0.0-1025-nvidia #26~24.04.1-Ubuntu SMP PREEMPT_DYNAMIC Tue Nov  3 19:27:25 UTC 2 aarch64 aarch64 aarch64 GNU/Linux`
- supporting: `2026-11-26T22:56:09.6920827Z runner: gx10-arm64-linux-3  os: Linux  arch: ARM64  workspace: /home/eaguiar2015/gx10-runner-3/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca`
- supporting: `2026-11-26T22:56:10.5510346Z   lightgbm   MISSING (ModuleNotFoundError)`
- supporting: `2026-11-26T22:56:10.6499484Z passwordless sudo: NO`
- supporting: `2026-11-26T22:56:10.6511782Z /dev/nvme0n1p2  916G  697G  173G  81% /`
- supporting: `2026-11-26T22:56:11.3413283Z github.com: 200`
- note: workflow_dispatch-only (0 crons), 8 runs total; latest run 2026-11-26T22:56:06Z (18 days stale — nothing scheduled). Real probe on self-hosted gx10-arm64-linux-3 (ARM64, 20 cpus, 121Gi RAM, egress 200/200, python 3.12.3, numpy/pandas/scipy/sklearn/pymysql/yfinance/xgboost/requests OK). Warnings: lightgbm MISSING (ModuleNotFoundError), passwordless sudo NO, root disk 81% used (697G/916G).
- run id resolved from this workflow's own `runner-smoke-test-linux.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
