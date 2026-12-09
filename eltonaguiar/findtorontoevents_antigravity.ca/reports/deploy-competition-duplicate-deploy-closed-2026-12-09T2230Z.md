# `deploy-competition-to-site`: the duplicate-deploy worry does not hold up

**Checked 2026-12-09T22:30Z.** This was on the open list as *"1,013 runs / 1,454 min from 4 `workflow_run` upstreams plus
7 push paths - duplicate-deploy candidate"*. It is not.

## What the runs actually do

12 runs fired in **42 minutes** (21:26Z -> 22:08Z), all `workflow_run`, all on `main`, all `success` - one every ~3.5
minutes. Sampling 8 of them and separating **real output from echoed script text**:

| time (Z) | outcome |
|---|---|
| 22:08:08 | DEPLOY |
| 21:57:19 | **SKIP** |
| 21:43:13 | **SKIP** |
| 21:36:02 | DEPLOY |
| 21:33:08 | **SKIP** |
| 21:26:05 | DEPLOY |
| 21:08:00 | DEPLOY |
| 20:57:09 | **SKIP** |

**4 SKIP / 4 DEPLOY.** A skipped run prints `skip: every sentinel artefact already matches the live copy` and does not
touch FTP. A deploying run prints `=== Deploying Algorithm Competition Arena to findtorontoevents.ca ===`, `Upload
complete`, `=== Deployed to findtorontoevents.ca ===`.

So the diff gate works as designed: **the workflow is triggered twice as often as it has work**, and the second half is
correctly refused. At ~30-40 s per no-op run and ~17 runs/hour, the waste is roughly **10 minutes a day** - real, but not
the 1,454-minute problem the run count suggested.

## A measurement trap I nearly fell into

The first log pass flagged `::warning::FTP credentials not configured. Skipping deploy.` and I was one step from reporting
**"green run, deploy silently skipped"** - the eighth silent failure of the day.

It is not. Those lines carry the `^[[36;1m` prefix that means *the shell is echoing the command it is about to run*; the
execution output two lines later is `Upload complete` / `=== Deployed to findtorontoevents.ca ===`. Filtering echoed
commands out (`not line.lstrip().startswith("^[[")`) is what separated them.

**This is the same class of error as the ANSI-escape bug from earlier today** (W#208): the log renderer's formatting is
not the program's behaviour, and a `::warning::` inside a `run:` block appears **twice** - once as source text, once (if at
all) as an annotation. A grep for the string cannot tell them apart; the position and prefix can.

## Verdict

`deploy-competition-to-site` stays **GREEN_VERIFIED**. It is triggered more often than necessary, which is a trigger-side
question (`workflow_run` from four upstreams), not a defect in the workflow. If someone wants the 10 min/day back, add a
concurrency group or gate the upstream list; nothing here justifies touching the deploy logic.
