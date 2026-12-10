# Payload lag is now 15.4 minutes (was ~49) — and the freshness badge cannot tell 15 minutes from 23 hours

**Measured 2026-12-10T13:28Z**, HTTP only (the token's core REST bucket was 0/5000 until 13:48:07Z).

## 1. The user-visible effect of the faster deploy

| | corpus capture 2026-12-09 | now |
|---|---|---|
| payload `generated_at` → now | **~49 min** | **15.4 min** |
| payload `Last-Modified` | — | 13:18:57Z |
| deploy step | median 47.5 min | **3.68 min** |

The lag figure the corpus recorded as "normal for a 3-hourly 63–125 min job" has fallen by two thirds because the job itself
dropped from 100.2 to 55.6 min. This is the same fix measured from the other end: a viewer now sees data ~15 minutes old
instead of ~50.

Payload is 20,413,217 B decoded (0.67 s over the wire, gzip), with `recent_closed` 3,500 and `active` 11.

## 2. "The page should show payload age" — it does. That item is closed.

`dashboard_freshness.js` renders `Generated: … EST — {age}` per section (line 78) and colour-coded badges per data source.
It is client-rendered, which is why the **static** HTML contains 0 occurrences of `Generated:` — a reviewer grepping the served
page for an age string would wrongly conclude there is none.

## 3. The badge thresholds are wrong for a 4-hourly feed

```js
if (ms < 24 * HOUR)  return { level: 'green',  label: 'FRESH', ... };
if (ms < 72 * HOUR)  return { level: 'yellow', label: 'AGING', ... };
return                        { level: 'red',   label: 'STALE', ... };
```

`/audit` is regenerated **every 4 hours** (`10 */4 * * *`). With a 24-hour green threshold, a payload **23 hours old — six
consecutive missed regens — still renders a green FRESH badge.** The badge cannot distinguish today's 15-minute payload from
yesterday's.

This is the same mistake the workflow file itself warns about for the deploy gate:

> `deploy_freshness_max_age_hours` must move with the cadence or "a 4-hour cadence with a 3-hour threshold would turn every
> late-window run red"

That reasoning was applied to the CI gate and **not** to the UI badge. The fix is a threshold tied to the cadence: green below
~6 h (one cadence + 50% slack), yellow to ~12 h, red beyond — or derive it from the cron so the two cannot drift.

**Not changed yet:** branch + PR need the authenticated API, which was still at 0/5000 this cycle. Recorded here so the next
cycle applies it rather than rediscovering it.

## Why this matters for the page's purpose

The corpus's own finding was that `/audit` exists to prevent misreading a stale or flattering number as current. A freshness
badge with a 24-hour green band does not do that for a 4-hourly feed — it tells the reader "FRESH" through six failed regens.
