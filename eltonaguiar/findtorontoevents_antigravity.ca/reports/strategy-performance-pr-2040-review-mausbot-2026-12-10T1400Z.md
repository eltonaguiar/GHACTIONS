# PR #2040: strategy-performance guard review

Reviewed 2026-12-10; review only, no workflow fix or merge.

## Verdict: needs changes

At PR head `99eddb9bfd9ed913c6c2d186f712c8be95dd3b6c`,
the [changed workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/99eddb9bfd9ed913c6c2d186f712c8be95dd3b6c/.github/workflows/strategy-performance-no-regression.yml#L66-L103)
loads the base count before reading the head, but its new `FileNotFoundError`
branch exits successfully regardless of that base count. If the file is tracked
on the base and deleted by a PR, that path change can trigger this workflow and
the entire coverage regression is accepted. The notice also incorrectly asserts
that the file is absent from main in that scenario.

Reproduced by executing the exact PR-head Python heredoc with a mocked `git show`
returning a dictionary of ten base strategies and a missing head file. It printed
the new notice and exited 0. This is a synthetic edge-case reproduction, not an
observed production deletion. Fail a missing-head comparison when the base has
the file; skip only when both sides lack it, or move enforcement to the writer.
Add tests covering both cases.

The workflow's [path filter and existing comments](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/99eddb9bfd9ed913c6c2d186f712c8be95dd3b6c/.github/workflows/strategy-performance-no-regression.yml#L12-L28)
also explain that the current generated, ignored runtime file is not protected
by this PR guard; this change does not add runtime protection.

## Run evidence and qualification

[Run 48284557385](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284557385)
is a failed push run, head `73ce5df93dc496d6691258f564bfec7488729149`,
with zero jobs in the GitHub jobs API. Its [workflow at that head](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/strategy-performance-no-regression.yml#L30-L53)
contains unresolved conflict markers. No job log exists for this run, so it
does not establish that the job executed or failed from FileNotFoundError.
The claim that every failure was caused by the absent file is not established.

At review time the PR was open, mergeable with merge state `unstable`; CI Tests
run [48560422134](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48560422134)
was in progress. No merge was performed.
