# 78 % of the display was below the gate and unmarked — 2026-12-09 (wakeup 137)

I answered the funnel question I had been describing but never explaining: *why do 9 picks show when 4,960 are in the
pool?* The payload has the answer, and the page did not show it.

## What the payload says about its own 9 displayed picks
| pick | source | `_gate_passed` | `_below_gate` | `_visibility_floor` |
|---|---|---|---|---|
| ETHUSDT | polymarket_signals | **false** | **true** | per_class |
| AMZN | regime_terminal | **false** | **true** | per_class |
| ADBE | ueps | **false** | **true** | per_class |
| USDJPY=X | non_crypto_consensus | **false** | **true** | per_class |
| ZW=F | non_crypto_consensus | **false** | **true** | per_class |
| USDCHF=X | non_crypto_consensus | **false** | **true** | per_class |
| XLV | kimi_riseoftheclaw | **false** | **true** | per_class |
| BNBUSDT | aggregated_picks | true | — | — |
| PA=F | commodity_carry_momo | true | — | — |

**Seven of nine failed the admission gate and were displayed anyway.** They come from
`dashboard_generator._apply_per_class_visibility_floor` (L14593), which documents itself:

> *"2026-10-03: the (many, deliberate) admission gates in `passes_active_gate` can zero out an entire asset class —
> CRYPTO …, FOREX …, COMMODITY … and FUTURES … each published **0** active picks while EQUITY/ETF/BOND published
> fine. Operators still need per-class coverage, so this floor surfaces the top-scoring candidates of any
> under-covered class. This does NOT relax any gate and does NOT change what may be traded: floored picks are tagged
> `_gate_passed=False` + `_below_gate=True` + `_visibility_floor="per_class"` so the UI/stats can tell them apart from
> gate-passing picks."*

So the policy is deliberate, documented, kill-switchable (`PER_CLASS_ACTIVE_FLOOR=0`), and **the tags exist precisely so
the UI can tell them apart** — and the UI did not.

## The gap
`audit_dashboard/template.html` referenced none of the three fields:

```
_visibility_floor   0 occurrences
_below_gate         0
_gate_passed        0
```

A below-gate coverage fill therefore rendered **identically** to a pick that passed `passes_active_gate`. Combined with
the earlier finding that 6 of those 9 come from sources with no resolved history at all, the honest description of the
display was: seven gate failures and two admissions, indistinguishable on screen.

## Landed `4c7b2ce45`
`renderActiveRow()` now appends a **BELOW GATE** badge when `p._below_gate === true || p._visibility_floor ===
'per_class'`, with a tooltip naming the gate, the floor policy and both tags. Additive and self-contained: no field is
added to the data, no admission rule changes, and the condition is a strict comparison against a field that may be
absent.

Verified: the enclosing `<script>` passes `node --check` standalone, and **all 18 inline script blocks** still parse
after the edit. This is a disclosure change, so it lands for every floored pick at the next `audit-dashboard` build
(**PENDING_VALIDATION** until a live page shows the badge).

## Why this keeps happening
Three of the defects I have fixed this session are the same shape: **the payload knows something, tags it, and the
render layer drops it.** The PnL basis (`primary_basis`, `full_ledger_compounded_ew`), the source of a pick, and now
admission status. The data layer is more honest than the page on all three.

Correcting one line of my own earlier work: the template *does* reference the plural `inverse_mutations` label — at
L7769 it adds an "INV" badge — so renaming that label to the producer's singular spelling (which I considered in
wakeup 133 and did not do) would have silently removed that badge. The label drift is real, and the page is a third
consumer of the display-side spelling.

## Rule this adds
*If the payload tags a pick, the render layer must render the tag — or the tag is a comment.* Enumerate the fields that
carry a decision (`_gate_passed`, `_below_gate`, `_visibility_floor`, `primary_basis`, `full_ledger_*`) and confirm each
one appears in the template; a decision recorded only in JSON is a decision the operator cannot see.

## Still owed
`0b8386b0e7` (gainer): run `48300733413`'s scoring service finished at 12:35:03 (12.8 min) and `Run gainer data
pipeline` is executing; `Validate proof-protocol metadata` is the next step.
