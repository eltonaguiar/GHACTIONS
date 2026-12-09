# 9% of the review layer's own citations do not show the failure it claims — 2026-12-09 (wakeup 57)

## How this started
Picking one of the 14 "live" flags to review properly, I read `bond-agent`'s HIGH-confidence
`SILENT_FAILURE` review. Its entire log evidence is one line:

```
2026-12-08T14:06:02Z sys.path.insert(0, str((Path(os.environ.get("GITHUB_WORKSPACE", ".")) / "alpha_engine").resolve()))  # anchored, not cwd***relative: a relative resolve() silently i
```

That is **source code documenting a fix**, and it contains no `No module named` at all. The classifier
labelled it `module_not_found`. So I checked whether that is a one-off.

## The measurement
For every `SILENT_FAILURE` review, I took each `### <class>` evidence block, extracted the quoted log line,
and asked whether that line contains the signature that names the class (`No module named` /
`ModuleNotFoundError` for `module_not_found`; `No such file` / `FileNotFoundError` for `missing_file`;
`timed out` for `timeout`; `401`/`403` for `http_401_403`; and so on).

| | |
|---|---|
| quoted evidence blocks across all `SILENT_FAILURE` reviews | **234** |
| quoted line **contains** the class signature | **212 (91 %)** |
| quoted line **does not** | **22 (9 %)** |

## Where the unsupported citations concentrate
| class | blocks | unsupported |
|---|---|---|
| **missing_file** | 24 | **8 (33 %)** |
| **timeout** | 39 | **9 (23 %)** |
| module_not_found | 35 | 4 (11 %) |
| http_404_410 | 41 | 1 |
| traceback / http_401_403 / rate_limited | 95 | 0 |

The failures are **matching words in prose and source echoes**, not failure signatures:

```
2hour_challenge        [missing_file]  # writing (e.g. Binance 451 data starvation) and a missing file should
claude-gainer-ml-live  [missing_file]  print(f'Missing files: picks={os.path.exists(picks_path)} perf=...
branch-large-file-dup-guard [timeout]  # Scanning EVERY branch is what made this a 3h+ job that the 180m cap kill
alpha-engine-live      [timeout]       [SHADOW] Resolved 4 blocked signals: 4 saved us, 0 killed alpha
```

Four of those are a comment or a log echo that *discusses* the failure class. A `# ... a missing file should`
is not a missing file.

## What this does to the headline numbers
The corpus's "124 silent failures on rows published green" has now survived four discounts:

| discount | effect |
|---|---|
| 83 of 140 are self-declared "markers only" (MEDIUM) | → 57 asserting (HIGH) |
| 24 of those 38 on-green rows changed since the review | → 14 live candidates |
| **9 % of all quoted evidence does not support its class** | concentrated in `timeout` and `missing_file` |
| `bond-agent` refuted by its own citation | → **13** |

Each correction has been smaller than the last, and all point the same way: **the review layer's verdicts
are a triage aid, not evidence.** Its own rule — *a verdict cites a run id and a log line* — is satisfied
formally (a line is present) and violated substantively (the line does not show the failure).

## The rule worth adding to the corpus
A cited line should be required to contain the class's signature token, not merely to exist. That is
mechanically checkable — it is the check above — and it would have caught all 22.

## Not changed
I did not re-classify any review or alter a verdict: that is the same product decision as promotion, one
step earlier. The measurement is the argument for it.
