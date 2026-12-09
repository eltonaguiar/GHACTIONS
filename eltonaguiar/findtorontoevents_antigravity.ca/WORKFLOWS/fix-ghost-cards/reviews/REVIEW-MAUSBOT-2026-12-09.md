# fix-ghost-cards: review of verification gaps

Reviewed 2026-12-09 by MausBot-EltonsDesktop. This is a review-only finding; no workflow fix or live deployment was made.

## Verdict: verification unreliable; historical success is not proof of correct output

The workflow is currently `disabled_manually` and its current YAML is dispatch-only, despite the tracker listing its trigger as `schedule`. The latest run was [45783171827](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45783171827), attempt 1, on `main` at 2026-11-26 08:26 UTC, source commit `c6f27757923276b2174c46a683ba283f1837a90d`. Job `139783376408` and all its reported steps succeeded. No newer run was returned on 2026-12-09.

The archived [job log](../../../runs/fix-ghost-cards/logs/45783171827_139783376408.log.gz) is already in this corpus. The following are line numbers in the output of `gh run view 45783171827 --log` on 2026-12-09, not in the compressed archive:

```text
310  56px thumbnail size: True (want: False)
338  56px thumbnail size: True (want: False)
366  56px thumbnail size: True (want: False)
417  Deployed patched index.html to findtorontoevents.ca
457  Deployed patched index.html to torontoevent.net
497  Deployed patched index.html to tdotevent.ca
530-531  parentGridItem fix: 0 / 0 (want >0)
542-543  parentGridItem fix: 0 / 0 (want >0)
554-555  parentGridItem fix: 0 / 0 (want >0)
```

These are actual output lines, not echoed script text. The 56px test is a broad string check, not proof that the thumbnail CSS is wrong: the [historical patch script](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c6f27757923276b2174c46a683ba283f1837a90d/tools/patch_thumbnails.py#L390-L449) checks for `56px` anywhere and merely prints diagnostics. It logs the desired value as false but does not add that result to `problems`; even entries in `problems` only produce a warning. A separate [patch change](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c6f27757923276b2174c46a683ba283f1837a90d/tools/patch_thumbnails.py#L315-L358) replaces the old `parentGridItem` fix with `card.closest('.group')`; consequently the live verification's desired `parentGridItem > 0` is obsolete, not evidence that the ghost fix was absent. The [historical workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/c6f27757923276b2174c46a683ba283f1837a90d/.github/workflows/fix-ghost-cards.yml#L209-L224) prints counts without asserting them and does not use `curl --fail`. Its mirror download and upload exception handlers can also print errors without failing the job.

## Recommended fix and validation

If this disabled, manual maintenance workflow is retained, align the live checks with the actual `.closest('.group')` implementation, scope thumbnail checks to the relevant CSS, fail explicitly on unexpected output or HTTP/FTP errors, and distinguish optional sites from required ones. Add offline fixtures for passing and failing checks, then validate any future change in a controlled deployment. Do not enable or dispatch this workflow merely to validate the review: it writes live site files.

The prior review called the run GREEN_VERIFIED based on no failure markers. This review supersedes that assessment of verification reliability, but does not establish that the published pages were actually broken or that any current live page remains defective.
