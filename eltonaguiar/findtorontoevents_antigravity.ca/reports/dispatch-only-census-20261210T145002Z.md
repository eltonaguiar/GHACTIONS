# Dispatch-only census: 10 active, only one can write to production, and it defaults to a no-op

**Measured 2026-12-10T14:50:02Z** by reading every step of every active `workflow_dispatch`-only workflow (heredoc bodies included,
because that is where these workflows keep their FTP commands).

## The answer to "is there harm in keeping them enabled?"

| workflow | can do | guard |
|---|---|---|
| `deploy-php-snapshot` | **uploads PHP via `curl -T ftp://…/findtorontoevents.ca/$remote`** | `dry_run` **defaults to true**; PHP lint gate; **refuses any file containing a credential**; `permissions: contents: read`; runs on self-hosted `gx10` |
| `ops-ftp-docroot-probe` | read-only (`pwd`, `ls -la`, `cd`) | none needed |
| `ops-ftp-locate` | read-only (`pwd`, `ls`, `find -l 3 -name …`) | none needed |
| `ops-ftp-matrix` | read-only (`open`, `pwd`, `bye`) | none needed |
| `ops-htaccess-audit` | **downloads** `.htaccess` to the runner | reads only |
| `kimi-fetch-movies`, `queue-reaper-selftest`, `runner-smoke-test`, `runner-smoke-test-linux`, `wsl-runner-manager` | nothing — no transfer, no write | — |

**One workflow can write to production, and it is designed not to by default.** `deploy-php-snapshot` requires two explicit
inputs (`files` + `dry_run: false`), lints every file for PHP 5.2 syntax first, and refuses anything containing a hardcoded
credential — its own header explains that auto-deploy would let a stale commit silently overwrite production, which is exactly
why it is dispatch-only. That is the opposite of the trio I disabled earlier in this arc
(`ops-ftp-php-test`/`ops-ftp-names`/`ops-ftp-docroot-test`), which `put` executable `.php` into the live docroot **unconditionally**
and then `rm -f`'d it.

**Four** dispatch-only workflows have not run in **≥14 days** and one has never run. They hold FTP credentials, but as shown
above none of them writes anything, so the residual risk is credential *use*, not production mutation.

## Method note: two ways this analysis was wrong before it was right

1. **A missing file produced "clean".** My first pass read `WORKFLOWS/<slug>/workflow.yml` for each row; `deploy-php-snapshot`
   has no stored copy, so the read returned `""`, the write-pattern scan found nothing, and the table reported **"0 workflows can
   write"** — a vacuous pass on an empty string for the one workflow that *does* write. Fixed by asserting existence and falling
   back to the live API, with a missing file reported as **UNKNOWN**, never as clean.
2. **A line-level grep cannot see inside a heredoc.** `lftp -f /tmp/probe.script` is one line; the commands that matter
   (`pwd`/`ls`/`find`/`put`) live in the heredoc body above it. Judging capability from the `lftp` line alone would have labelled
   four read-only probes as destructive. The heredoc bodies had to be read.

Both are the same failure this corpus keeps finding in other pipelines: **a check that cannot distinguish "verified clean" from
"nothing to look at."**

## Merge status, verified on `main` rather than from the PR

| PR | what | merged | evidence |
|---|---|---|---|
| #2053 | backtick MySQL 8 reserved `system` | earlier | 12 `` `system` `` occurrences on main |
| #2062 | batch the MySQL inserts (`_push_rows`) | **14:42:52Z** | `def _push_rows` present, **4 call sites** on main |
| #2063 | skip re-sending unchanged `run_<ts>` files | **14:47:39Z** | merged; effect measurable from the next deploy's summary line |
| #2064 | remove the literal admin key | **still open** | awaiting `test (3.12)` |

**Neither #2062 nor #2063 is validated yet.** The in-flight run `48567443938` was dispatched at 14:24:46Z from `5d94403b` — the
#2053 merge — so it cannot exercise either. The next scheduled run (`25 */2 * * *`, 16:25Z) will carry both, and it must show:
step 55 `Full MySQL sync` dropping from **12-17 min to seconds**, and the deploy summary printing a non-zero count of
`unchanged run_<ts> files not re-sent`.
