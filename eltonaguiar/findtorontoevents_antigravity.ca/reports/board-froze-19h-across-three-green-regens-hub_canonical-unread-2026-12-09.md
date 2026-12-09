# The board froze for 19 h across three GREEN regen runs — a fourth masking path — 2026-12-09 (wakeup 62)

## What I set out to check
Whether regen run `48237612512` would move the hub. It had cleared `Freshness + anchor gates`
at 07:04:51Z — the step that failed on my run `48231151786`. The commit step then ran 9+ minutes
against its own declared `MAX_TOTAL_SECONDS: "480"`.

## What I found instead
The hub has not moved since `2026-12-08T13:44:55Z`, and **three regen runs concluded SUCCESS in
the meantime**:

| run | created (Z) | event | conclusion |
|---|---|---|---|
| `48129038238` | 2026-12-08T18:20:37 | schedule | **success** |
| `48197535595` | 2026-12-09T00:36:29 | schedule | **success** |
| `48222099705` | 2026-12-09T03:35:57 | workflow_dispatch | **success** |

## The mechanism, from the log of 48222099705
```
04:24:25Z  hub_canonical=false
04:24:32Z  Stale hub blocked from this commit (anchor/evidence gate did not pass)
04:24:45Z  Your branch is up to date with 'origin/main'.
```
The regen **did** rewrite `strategies_hub.json` (`regen_ok=true`, freshness ok, window ok). The
commit step then excluded the hub — that branch of the script is deliberate and correct — published
the incident artifacts, pushed nothing else, and the run concluded **success**.

## Why the verdict step missed it
It checked three flags:

```
freshness_ok   regen_ok   window_ok
```

`regen_ok` means *the file was rewritten*. It does not mean *the file was published*. The flag that
decides publication — `hub_canonical` — was read by the commit step and **never by the verdict**.

This is the fourth instance in this audit of the same shape: an absent signal read as a positive.
`48231151786` proved `regen_ok` was worth failing on. This is the sibling case, and it went unnoticed
because the run looked healthy.

## The fix — `3665a5f4d36b`
One check appended to the run-level verdict in `.github/workflows/strategy-exploration.yml`:

```yaml
if [ "${{ steps.gate.outputs.hub_canonical }}" != "true" ]; then
  echo "::error title=hub not published::the regen rewrote strategies_hub.json but the
    anchor/evidence gate did not certify it, so the commit step refused to publish it and
    the board stayed on its previous commit. A green run here means the board froze, not
    that it advanced."
  exit 1
fi
```

Verified on readback: YAML parses, the verdict step is still last, all four checks present, LF
preserved (no CRLF), 16,247 B, readback byte-identical to what was staged.

## Why the commit step itself is not the defect
`MAX_TOTAL_SECONDS=480` is checked **between** attempts; each attempt may add a fetch (≤120 s), a
pull (≤`GIT_PULL_TIMEOUT`) and a push (≤120 s). A step starting just under budget can therefore run
to ~14 min by design. It is not hung.

## Why a push has to be lucky at all — measured, not assumed
`main`'s last 40 commits: **median gap 10.0 s**, mean 21.3 s, 36 of 39 gaps under 60 s,
**173 commits/hour**, and **27 of 40 from `github-actions[bot]`**. The repo's own
`.github/scripts/safe_commit_push.sh` header says the same thing in its own words ("main takes a
commit roughly every 14s"). My earlier "a push every ~2 min" measured *workflow runs*, not commits;
the commit rate is an order of magnitude worse, which is why an 8-min push budget is realistic for
one large blob.

## Still open
The current run `48237612512` is still in `Commit updates` and the hub is still `76170434`. Whether
it lands is a race, not a conclusion — but whichever way it goes, the next non-canonical regen will
now be **red** instead of silent.
