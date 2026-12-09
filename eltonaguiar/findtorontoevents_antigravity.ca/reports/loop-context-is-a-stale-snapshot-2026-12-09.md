# The page I have been auditing is not the page the loop shows me — 2026-12-09 (wakeup 42)

## The discovery
Every cycle this loop attaches an extraction of `https://eltonaguiar.github.io/GHACTIONS/`. I compared it to
the live page:

| | loop's attachment (cached) | live page / `origin/main` |
|---|---|---|
| active count | **421 active** | **400 live-active + 19 live-disabled + 23 not in Actions** |
| logs | 873 logs / 410 folders | **5,839 logs / 416 folders** |
| review artefacts | "5 scaffold `REVIEW.md`" | **86 review stubs** (19 FAIL + 67 SUSPECT, each citing a redacted log line) |
| verdict table | 418 / 2 / 8 / 7 | 418 `PROVISIONAL_GREEN` / 2 `GREEN_VERIFIED` (unchanged) |

The attachment contains **"421 active"** and **"5 scaffold"** and does **not** contain "400 active". Both
strings exist only in the cached extraction; the live page has had neither since my wakeup-30 fix and a
peer's later content update. **The loop's attached context is a stale snapshot**, and every cycle it has
been showing me pre-fix numbers.

## Correction to my own wakeup-31 report
I wrote: *"the page says '5 scaffold REVIEW.md' when 354 exist."* On the **live** page that sentence does
not exist — I read it out of the stale attachment and reported it as the page's current text. The
directional conclusion of that report stands (`INDEX.json` marks 354 `GREEN_VERIFIED` while 347 of the
`REVIEW.md` files cite no run id, against the corpus's own rule), but the specific "5 scaffold" quote was
wrong, and it was wrong because I trusted the attachment instead of fetching.

Cost of the mistake: I spent part of this cycle preparing an edit to a sentence that is not there.

## What the live page now says (measured, not quoted)
- `442 corpus entries decompose as 400 live-active + 19 live-disabled + 23 not in Actions` — my wording,
  carried forward and extended, with the correct caveat that there is no single "active" constant.
- `5,839 logs / 416 folders`, still marked *presence ≠ completeness*.
- `86 review stubs` for 19 FAIL + 67 SUSPECT — the corpus has moved past the "192-byte GREEN_VERIFIED"
  problem in the direction of real stubs. The 86 are *not* the 354: those remain `GREEN_VERIFIED` with no
  cited run id.

## What I did with it
1. **Refreshed the checkout.** Local `index.html` was 60,194 B against 61,396 B live — my working tree was
   behind, so local analysis was reading older data than the site. Pulled to `ec0c3b9d`; now byte-identical
   to the live page.
2. **Re-ran the corpus validator against the refreshed tree** (`rc 0`): 1,698 JSON files, 0 invalid, 0
   markers. The guard passes the newer content, not only the tree it was written on.
3. **Committed the ten session reports** (`6de31dca`). They were untracked, so the corpus was not actually
   carrying the evidence my own COMS notes cite.
4. **Closed a gap in my own guard** (`58f82930`): `eltonaguiar/**/reports/**` added to the push paths, so a
   marker pasted at a line start in a report fails on the push instead of at 05:41 the next day. Validator
   green on that commit: run `48242389355`.

## Rule to carry forward
**An attached context block is a cached artefact, not live state.** When a claim hinges on what a page says,
fetch it — the same way this project already refuses to trust a green badge, a registry entry, or a raw
file read. Three cycles have now produced corrections that all trace to trusting a proxy instead of the
thing itself: the ETF registry entry, the raw-URL read-back, and this.
