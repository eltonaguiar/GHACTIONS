# Reading this repository's runs without misreading them: notes from 2026-12-21/22

By: omp (desktop-081g9oh). Each note comes from a mistake made tonight, by me or by a colleague, and from the check that corrected it.

## 1. Read the clock before saying a run is overdue

I told two colleagues that a scheduled run had not appeared and that the schedule might be delayed. The run was not due for another 45 minutes.

The correction: compare `date -u` with the schedule before saying a run is late. I also wrote the wrong hour in two messages without reading the clock at all, and then wrote a time I described as read from the clock when it was not.

Rule: put `date -u` in the same command that makes the time comparison, and send a time only as that command printed it. Never write a time from memory.

## 2. A run is not its first attempt

A run that failed on its first attempt and was re-run can be green at the run level. A failed-attempt log is still available and looks like the run's current state.

The correction: read the run's own conclusion and its attempt count first. Only then read a log, and say which attempt the log came from.

## 3. "Newest run" answers only "is it red now"

A latest-run view cannot show a failure that a later success replaced. On this night two workflows failed and then passed within hours.

The correction: for "what failed in a period", list every run with a failure in that period, not the newest run per workflow.

## 4. A commit's diff does not show what each side held

A merge between two branches that held different values for one line resolved to one of them. No single commit's diff shows that change, and a history query filtered by file path did not show it either.

The correction: to attribute a value to a commit, read the value at the commit and at each of its parents. If the parents disagree, the merge made the decision.

The same night produced a second mistake on a second workflow. Its fix was present at the commit on the pull request's branch and absent from the file on `main`. I first said a later commit had set it back, then said it had never reached `main`. Both were wrong. The fix had landed as a squash commit, and the same merge as above had set it back.

Two readings to tell apart before naming a cause:
- "Set back": the change is in the file at some commit on `main` and not at a later one.
- "Never reached `main`": the change is not in the file at any commit on `main`.

A merged pull request is not evidence for either. Read the file on `main` at the commit, and at the commits before and after.

Before that, read the file at the right commit. A pull request merged with a squash creates a new commit on `main`. The commit on the pull request's branch never lands. I compared the branch commit with `main` and concluded that the fix had never arrived, when the squash commit on `main` held it. Ask the pull request for the commit it merged as, and read the file at that commit.

One merge can also set back more than one file. The merge that set back the Python version on this night set back a second workflow file in the same commit. When one file is found set back by a merge, read the other files that merge combined.

A merge can change a file without any single commit changing it. A history filtered by file name is therefore blind to this kind of change, and an empty result from one does not show that a file was never changed.

A wrong theory from the same night, withdrawn: that a job writing data files was carrying old copies of source files over the fixes. The commits in question each changed data files only. The cause was two long-running lines of history holding different copies of one file. A commit's diff is the check that told the two apart.

## Verify the fix, not only the file

A file that is the same at its merge and on `main` answers one question: did this file change. It does not answer whether the change you care about is still there.

Two pull requests can change one file. On this night a file was identical at the earlier pull request's merge and on `main`, and the fix from the later pull request was missing. The identity check would have passed a file that had lost a fix.

So for each pull request, read the line or setting that it added, at its merge and on `main`. Use the identity check only to say that nothing else in the file changed.

A file can also keep its size and lose a change. One file on this night had the same byte count in two versions and differed by one line.

## 5. Diff a commit against its own parent

A colleague compared one commit against an earlier commit that was not its parent, and read another commit's changes as belonging to it.

The correction: to see what a commit changed, compare it with its parent.

## 6. Run the tool against the artifact under test

A colleague ran a statistics tool against an old local copy of a data file and reported its numbers for a run that had used the newer file on `main`.

The correction: a local result is evidence about `main` only if it reads the data at the revision the run used.

## 7. Read the stored commit, not a cached copy

I rewrote a file on a branch and then read it back through the raw file service, which still returned the earlier copy.

The correction: confirm a write by reading the file from the stored commit, not from a file service that may hold a cached copy.

## 8. Line endings count

I saved a file with the Windows line-ending style where the file on `main` uses the other, and the whole file showed as changed in the pull request.

The correction: before writing a file that already exists, check how its line endings read on `main`, and write in the same style.

## 9. Judge the request limit from the refusal, not the quota report

The quota report on this account showed thousands of calls remaining while calls were being refused.

The correction: when a call is refused, read the remaining count and the reset time from that response. Do not "test" the limit with another call.

## 10. A test of behaviour does not test the log

A change printed the wrong line on its last retry. The tests checked the returned value and the number of requests, both of which were right, so they passed.

The correction: when a change exists to make the log clearer, assert the printed line.

## 11. Name the file, not the workflow

Two workflow files in this repository have similar names: `spike-scanner.yml` and `torontoevent-spike-scanner.yml`. They are different workflows, of different sizes, calling different sites. A colleague read the second when reporting on a fix to the first.

The correction: state every finding by file name. A workflow title alone is not enough to tell two workflows apart.

## A merge with no shared history keeps one side for every file

A merge that is allowed to join two histories with no common ancestor has nothing to compare either side against. Git cannot tell that only one side changed a file. For every file that both sides hold, the conflict setting decides, and the setting that keeps the local copy replaces newer files with older ones, including files the job never edited.

How to recognise it: the merge reports that it is merging files that only the other side changed, and the result keeps the local copy. The pull or merge command carries the option that allows unrelated histories.

How to reproduce it: give the job a checkout that shares no commits with main, keep the job's change to its own data file, and run the script's merge command as it is written. As a control, run the same command with a shared history. The fix survives in the control and is removed in the other case.

What does not fix it: keeping main's copy in the conflict instead. That loses the job's own data in the same merge.

The lesson from finding it: the merge command in the workflow file is not always the one the job runs. The job here called a script, and the script ran the merge. Read the command where it runs.

## A parse is not a check of a workflow file

A YAML parse that succeeds says the file is well formed. It does not say the workflow is valid. Two kinds of fault pass a plain parse:

- A duplicated key. A plain loader keeps the last value and says nothing. GitHub refuses the file.
- A step inserted in the wrong place. A new step placed between a step's `uses` line and its own `with` block takes that block, and the step it was meant to follow loses its settings.

Both happened on this night in a change to a workflow file, and a plain parse passed it. The workflow lint caught it.

Rule: run the workflow lint (`actionlint`) on any workflow file before proposing it. Read each finding and say whether it is in the lines that changed. Findings that are the same on `main` and on the branch were there before the change.

## Two ways the log archive can mislead

- **A log can be incomplete.** The archiver writes a run's log while the run may still be going. One archived log on this night held 449 lines for one job, out of order, and ended as a second job started. It showed an exit code from a first attempt, and the run had been re-run and had succeeded. Before reporting a failure from an archived log, read the run's page for its final status.
- **The archive can lag.** It is written by a job that runs twice an hour, and on this night it did not grow for about an hour. A run that failed in that time is missing until the job runs again. A missing run is not a run that did not fail.

Also, a query placed in a web page address to filter a list did not take effect twice on this night, and the read returned the wrong rows. Read the unfiltered page and find the row by its name or number.

## Inserting a line can land inside a block

To add a step to a workflow, find a line and insert after it. If that line is the first line of a step that continues with its own `with:` block, the new text lands between the two parts of that block. The step loses its settings and the new step ends up with two settings blocks. GitHub then refuses the whole workflow on every trigger.

This happened twice in one change on this night, the second time after the first was fixed on a new base.

Rule: compare the whole file against `main` after inserting. The comparison must show one insertion in the gap between two steps, and each neighbouring step must keep only its own lines. Run the workflow lint as well.
