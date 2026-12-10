# PHP 5.2 gate review — 2026-12-10

**Verdict: MASKED** — a successful gate does not establish PHP 5.2 compatibility.
This is review documentation only; no workflow or validator fix was made.

## Evidence

- At [main b75516e, workflow lines 44–53](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b75516eb865aa8bbe41c05e551c234dc30638790/.github/workflows/php52-gate.yml#L44-L53), the gate runs the validator over `investments` and then regression tests. [Validator lines 11–20](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b75516eb865aa8bbe41c05e551c234dc30638790/tools/validate_php52.py#L11-L20) require a comma, equals sign or greater-than sign in a single-line short array, or an opening bracket at the end of a line. Reproduced using that exact revision: `<?php` followed by `$x = [];` and `$y = [1];` reports `PHP 5.2 validation passed: 1 file(s)` despite both short-array literals requiring PHP 5.4+. Thus the green gate can approve code that the stated production PHP 5.2 host cannot parse.
- The validator [lines 62–82](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b75516eb865aa8bbe41c05e551c234dc30638790/tools/validate_php52.py#L62-L82) also reports success with zero files: invoking it on a nonexistent directory produced `PHP 5.2 validation passed: 0 file(s)`. The [test parametrization filters out missing paths](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b75516eb865aa8bbe41c05e551c234dc30638790/tests/test_php52_goldmines.py#L23-L30). Fail closed on missing paths, directory traversal errors and zero scanned files.
- Latest completed runs [48284369843](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284369843) and [48265920324](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48265920324) failed on non-main branches on Dec 9 and both report zero jobs. No job log is available to establish their cause; do not infer a PHP failure.
- The latest successful run sampled, [48164923894](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48164923894), actually scanned seven files and passed seven tests (redacted log excerpt, original log lines 257 and 271). This confirms work occurred, not full compatibility.
- The sampled job itself ran 23 seconds; pytest installation was approximately five seconds. No consequential cache bottleneck was established from this sample.

## Action

Replace or augment the regex gate with a reliable PHP 5.2-compatible parser/linter and add regression cases for empty and single-element short arrays. Fail closed if the target is missing, traversal fails or no PHP files are checked. Confirm behavior on the next real run. The older `GREEN_VERIFIED` corpus verdict should not be read as proof of compatibility.
