# The pre-fix run proves the hole: it published with both guards skipped — 2026-12-09 (wakeup 141)

Run **48269989336** finished with **failure** at 12:44Z after **114 minutes** of job time (197 minutes elapsed from its
09:22 tick). Its step table is the completed version of evidence I had only seen in progress:

| step | conclusion |
|---|---|
| Freshness tripwire — anti_overfit + walkforward | success |
| **Commit updated data** | **failure** |
| **Enforce strict JSON on audit data sidecars** | **skipped** |
| **Reject future recording-time (vintage/provenance) stamps** | **skipped** |
| **Deploy to all 3 FTP sites (sequential, per-target verified)** | **success** |
| Verify deploy freshness (payload generated_at, not rendered prose) | success |

So the publish **went out**. The deploy succeeded and its freshness check passed — while the two content guards that
exist to veto that publish were skipped, because `Commit updated data` failed and neither guard had an `if:`.

That is exactly the hole `0b53fd388` closed (wakeup 128: `if: always()` on both guards). This run predates the fix — its
checkout is `05e438250` from 09:0x — so it is the **"before"** half of the comparison, now complete rather than implied.

## The "after" half is running
The pending run started as soon as this one ended: **`48301631632`**, schedule (the 12:10 tick), created 12:26:37,
sha **`fb707aa5e`**, now **in progress**.

Ancestry, from the compare API rather than a shallow clone:

| commit | in `fb707aa5e`? | evidence |
|---|---|---|
| `0b53fd388` (guards `if: always()`) | **yes** | `ahead_by: 21` |
| `e2e59c6995` (PnL-basis disclosure) | **yes** | `ahead_by: 107` |
| `65e371c3f` (BELOW GATE badge) | **no** | compare 404 — it is *newer* than the run's sha |

So this one run tests two pending fixes at once:
1. **`0b53fd388`** — *if* its `Commit updated data` fails again, the guards must now **run** instead of skipping, and the
   deploy must be skipped if either fails. If the commit succeeds, the fix is not exercised and stays pending.
2. **`e2e59c6995`** — the deployed page must show the PnL basis line (`full ledger:` where it was 0).
3. **`4c7b2ce45`** is not covered — the badge needs a later build.

## The timeline, with ρ behaviour visible
- 09:22 tick → job began 10:51 (89-min queue) → failed 12:44 → **197 minutes end to end** against a 180-minute cron.
- The 12:10 tick queued at 12:26 and started immediately on that failure: the backlog drained one run and the group is
  busy again. Each run consumes slightly more than its cadence, so every tick arrives to find the group occupied.

## Rule this adds
*A failure that publishes is the most dangerous shape.* This run is red, so it reads as "nothing happened" — but the
site received a new payload that no content guard had approved, and the check that passed verifies the payload is
**new**, not that it is **valid**. Redness and non-publication are different properties, and only one held here.
