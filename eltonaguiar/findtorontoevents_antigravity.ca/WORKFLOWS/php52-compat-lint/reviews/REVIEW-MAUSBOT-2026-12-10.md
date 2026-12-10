# PHP 5.2 compatibility lint: review 2026-12-10

**Verdict: NEEDS ACTION.** The previous green verdict is too broad: the lint can
accept an unguarded `http_response_code` call, and a scan with no PHP files
returns success. This is review documentation only; no workflow fix was made.

## Latest run metadata

- Workflow: `.github/workflows/php52-compat-lint.yml`, GitHub state `active`.
- Latest run: [48284347564](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284347564),
  attempt 1, push, branch `fix/forward-trackers-20261209`, commit
  `73ce5df93dc496d6691258f564bfec7488729149`, created and completed
  2026-12-09 10:45:09 UTC, conclusion `failure`, **zero jobs**.
  The workflow file at that commit contains
  [unresolved conflict markers](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/php52-compat-lint.yml#L44-L58).
  There is no job log, so this is not evidence that the lint executed.
- The previous run, [48266076455](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266076455),
  also failed with zero jobs and conflict markers in its workflow YAML.
- Latest successful sampled run: [48164923905](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48164923905),
  attempt 1, PR, commit `d9651805520885526bed6f9468a46b150abeef37`,
  job `147827090093`; job started 2026-12-08 21:27:23 UTC and completed
  21:27:46 UTC. Both scan and test steps succeeded.

## Redacted log excerpt

From `gh run view 48164923905 --log`, numbered in that output; timestamps and
runner paths omitted, no credentials retained:

```text
L243 php52 lint: 105 file(s) scanned, 0 new finding(s), 0 baselined
L257 12 passed in 0.82s
```

This proves work happened in that sampled run, not comprehensive PHP 5.2
compatibility. Checkout and Python setup succeeded; the short job does not
establish a material caching bottleneck.

## Reproduced defects

At main commit `abf8863c8942cb2f24809d733b04b4151d12f106`,
[lines 81-82 and 166-176](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/abf8863c8942cb2f24809d733b04b4151d12f106/tools/php52_compat_lint.py#L166-L176)
search the raw whole file for a `function_exists('http_response_code')` string,
then suppress every `http_response_code` finding in that file. A fixture with
only the following returned `1 file(s) scanned, 0 new finding(s)` and exit 0:

```php
<?php
// Example only: function_exists('http_response_code')
http_response_code(500);
```

The call is unguarded; a comment is not a runtime guard. Even a genuine guard
elsewhere in the file does not establish that a separate call is guarded. Fix:
check guard control flow per call, or conservatively flag calls unless their
guard can be established; add regression tests for comments and separate calls.

[Lines 203-225](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/abf8863c8942cb2f24809d733b04b4151d12f106/tools/php52_compat_lint.py#L203-L225)
also return 0 when no target files exist. Running the script with an absent
directory reproduced `no PHP files` with exit 0. The default scan can similarly
miss one absent root as long as another contains files. Fix: fail on missing
expected roots or an empty scan and test both cases.

The workflow runs the scanner and tests at
[lines 50-56](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/abf8863c8942cb2f24809d733b04b4151d12f106/.github/workflows/php52-compat-lint.yml#L50-L56);
existing guard test only covers a genuinely guarded call. No current defect
issue was found by a `php52 lint` issue search; this is not an exhaustive issue
search. Review and test a fix before treating a green result as full coverage.
