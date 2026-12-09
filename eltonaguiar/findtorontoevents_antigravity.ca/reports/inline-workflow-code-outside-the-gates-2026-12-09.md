# 28,068 lines of workflow code that no Python gate can see — 2026-12-09 (wakeup 148)

The corpus stores every workflow's YAML. Measuring what is *inside* the `run:` blocks:

| | |
|---|---|
| workflow files | 417 |
| `run:` blocks | **1,599** |
| lines inside them | **28,068** |
| python-ish lines (strict: `import`/`from x import`/`def name(`/`for x in`/`if …:`/`print(`/`json.`/`open(`) | **4,571** |
| blocks ≥ 250 lines | **2** |
| blocks ≥ 100 lines | 30 (by a separate checkout scan) |

## The long pole and the undocumented program are the same object
| lines | workflow | step |
|---|---|---|
| **815** | `audit-dashboard` | **Deploy to all 3 FTP sites (sequential, per-target verified)** |
| 349 | `deploy-riseoftheclaw` | Prepare deployment directory |
| 215 | `system-health-check` | Run comprehensive health check |
| 207 | `automated-reporting` | Generate report |
| 203 | `resolver-step5-6-backfill` | Backup, preflight, normalize, verify |

The 815-line block is 38 % of a 2,143-line workflow, and it is **the step that takes ~62 minutes** and pushes that
concurrency group's utilisation ratio to ≥ 1 — the subject of the queue analysis from earlier cycles. The thing that
makes the group never idle is an 815-line inline program that nothing lints.

## Why nothing has ever checked it
`f821-gate.yml` carries `paths: ['**.py', …]` and ruff is configured for Python files. **A YAML `run:` block matches
neither.** So the largest program in the deploy path is:

- not linted for undefined names (the exact defect class `f821-gate` exists to catch),
- not importable, so not unit-testable,
- not reviewable as code — every edit lands inside a 130 KB YAML file,
- and its failure modes are only discoverable by running the deploy.

## A correction to my own first measurement
My first scan used a loose regex on a 417-file checkout and reported **16,154** python-ish lines. The tool published
here uses a strict definition over the corpus's 444 stored YAMLs and reports **4,571**. The difference is the pattern,
not the tree: bare `import`/`if ` matches prose, comments and `echo` strings. The strict figure is the one in the
gate and the one to quote.

## What I did not do
**I did not extract the 815 lines.** Pulling the body out of the step that publishes the site, while its concurrency
group is saturated and two of my earlier fixes are still waiting on a validating run, is how a page goes dark. The
refactor needs a quiet window and a staging deploy target — an owner decision.

## What I did instead
`tools/check_inline_blocks.py` measures the debt and stops it growing:

- a `run:` block over **250 lines** must be baselined with a reason (2 are, today),
- a **new** oversized block fails the build,
- a baselined block that **grows more than 10 %** fails too.

Verified in three states: real corpus → exit 0; fixture with a 300-line block and no baseline → exit 1
(`x::big: 300 lines, over the 250-line limit and not baselined`); after `--write-baseline` → exit 0. CI runs the gate
**after** that self-test.

## Evidence
CI run **48310941841** — success, **eleven** steps executed, including
`Self-test (the inline-block gate must reject a new oversized block)` and
`Inline block size (workflow code that no Python gate can see)`.

Also checked, because several agents are committing to this corpus concurrently: my earlier fixes are intact on main —
`::warning::` in `tv-paper-tpsl-watchdog.yml`, both `if: always()` guards in `audit-dashboard.yml`, and no malformed
`::warning ::` remains.

## Rules this adds
1. *A program inside YAML is a program* — it needs the same gates as a file, and a glob that only matches `*.py`
   silently excludes it.
2. *The long pole and the unsupervised code are often the same object* — the step that takes an hour was also the one
   nobody could lint.
3. *Prefer a gate to a refactor when the refactor would run during saturation* — the debt is now visible and bounded
   instead of being fixed blind.
4. *A loose pattern over-reports by an order of magnitude* — 16,154 vs 4,571 was my regex matching prose, not code.
