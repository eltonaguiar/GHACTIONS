# Adjudication: dynamic-alpha-engine
**Verdict: GREEN_VERIFIED** · Run **48398642595** (success), log read, zero failure markers.
`[main 454ac58c] ALPHA ENGINE [2026-12-09 20:38 UTC] [skip ci]` and the store write is explicit about both sides:
    [STORE] wrote 75 owned rows, preserved 74 foreign rows (75 total)
That "preserved foreign rows" line is the single-owner-write primitive behaving correctly, worth citing as the reference
case for other producers writing active_picks.json.