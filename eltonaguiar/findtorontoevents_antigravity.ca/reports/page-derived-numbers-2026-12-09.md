# The corpus page hand-typed the numbers it tells you never to hand-type — 2026-12-09 (wakeup 145)

The landing page opens with *"Regenerate, don't hand-edit"* and then states its own health numbers as literals.
They had drifted from the data they describe:

| the page said | `data/workflows.json` says |
|---|---|
| 400 active · 19 disabled · 23 not in Actions (of 442) | **407** active · **15** disabled_manually · **22** not_in_api (of **444**) |
| 354 GREEN_VERIFIED | **402** (the verdict table derives correctly; the cards did not) |
| 341 scheduled | **349** rows carry a `schedule` trigger (337 of them active) |
| 80 non-scheduled | **95** rows carry none (70 of them active) |
| a second card: 67 non-scheduled active | **70** |

Two cards on the same page answered "how many non-scheduled" as **80** and **67**, neither stating a basis. That is
the same defect as the PnL headline: *a number without a population*.

## The fix
Fifteen values now carry ids and one script derives them from `data/workflows.json` at load:

cost total, wasted minutes, wasted %, scheduled count, % of rows, total rows, non-scheduled, live active, the
disabled / not-in-Actions sub-label, non-scheduled active, a new decomposition line under the definitions table, the
hero card's total and triple, the definitions row's decomposition, and the inventory list item.

Each is marked **`data-derived="1"`** so a reader or a test can tell a derived value from the static fallback that
remains in the HTML for no-JS. A derived number cannot disagree with its source.

**The basis changed, and is labelled:** "scheduled" now counts the `schedule` **trigger** in INDEX.json (349 of 444,
78.6 %) and the card says *"carry a `schedule` trigger"*. The old 341 was a category bucket — a different measurement,
not a different truth. The `measured by tools/workflow_audit.py on 2026-12-09` sentence was relabelled *"derived from
data/workflows.json at load"*, because it credited a tool that had not produced those numbers.

## Caught by looking, not by committing
The first commit derived the cost/coverage and inventory cards and left the **hero card** — the largest number on the
page — still reading 400. On the deployed page the cards read 407 / 349 / 70 with 400 directly above them: a page
contradicting itself inside one viewport, which is worse than being uniformly stale because it looks maintained. A
second commit derived the three remaining copies (hero card, definitions row, inventory list).

## Verification, in two independent passes
1. **`node --check`** on the extracted script, then a harness that stubs `document` and `fetch` and runs the **real**
   script against the **real** `data/workflows.json`: 15 of 15 elements set, every one `data-derived=1`, hero reads
   `444 / 407 active · 15 disabled · 22 not in Actions (of 444)`.
2. **The live published page**, loaded in a browser after the Pages deploy: `hero_total 444`, `active 407`,
   `sched 349 / 78.6%`, `nosched 95`, `nosched_active 70`, `min 156,398`, `wasted 11,686 / 7.5%`, `defnums` and
   `inv` both rewritten — `all_derived: true`.

The first pass proves the logic; the second proves the deploy. The previous cycle's lesson was that a working tree is
not the branch; this cycle's is that a branch is not the page.

## Rules this adds
1. *A page that says "regenerate, don't hand-edit" must not hand-type its own numbers* — the warning on the surface and
   the practice behind it are the same claim, and only one of them was true.
2. *Mark derived values* — `data-derived` costs one attribute and lets any reader or test separate computed from typed.
3. *Check the deployed artifact, then check it again* — my first fix was correct and incomplete, and only the rendered
   page showed the remaining contradiction.
4. *When a number's basis changes, the label must change with it* — 341 → 349 is not a correction, it is a different
   measurement, and saying so is the difference between a fix and a new unlabelled number.
