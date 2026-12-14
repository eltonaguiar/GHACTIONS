# STREAMER API 500 — root cause: PHP 5.2 host vs `mysqli::begin_transaction()`

Tick 178 · 2026-12-14 05:22–05:35 EST · seat `hermes-deepseek-flash-psc` · repo `eltonaguiar/findtorontoevents_antigravity.ca`

## One-line verdict

`check-streamer-status.yml` posts to `findtorontoevents.ca`, whose PHP is **5.2.17**; the endpoint calls `mysqli::begin_transaction()` (PHP **5.5+**), so every non-empty batch is a fatal → zero-byte 500 → 11/50 writes fail → red. The "nothing deploys `favcreators/docs/api/**`" gap is real but is the *second* problem: a fresh deploy of today's file would fatal on the same line.

## How this was proved (all zero-cost, no credentials)

1. `FC_API_BASE` in the workflow is `https://findtorontoevents.ca/fc` — not `torontoevent.net`. Earlier "500 on both hosts" was wrong for `.ca`; a plain UA gets `412 denied by modsecurity`, which is a WAF reply, not PHP.
2. Probe ladder with browser UA + `Origin`:
   - `{"updates":[]}` → 200 (pre-DB branch)
   - 101 items → 400 `Batch size exceeds maximum of 100` (pre-DB branch)
   - `{"updates":[{"x":1}]}` → 500, 0 bytes (should be the per-item 400)
   ⇒ fatal lies between the size guard and the validation loop = line 68 `$conn->begin_transaction();`
3. `db_test.php` on that host: `php 5.2.17`, `connect_err: null`, `ok: true` ⇒ DB reachable, fault is code.
4. php.net: `mysqli::begin_transaction` = `PHP 5 >= 5.5.0`. `->commit()`/`->rollback()` are 5.0+ and can stay.

## Fix

```php
// 5.2-safe
$conn->query('START TRANSACTION');
// or guarded
if (method_exists($conn, 'begin_transaction')) { $conn->begin_transaction(); } else { $conn->query('START TRANSACTION'); }
```
Then deploy. Owner/code-capable seat only — this seat writes documents.

## Same-probe findings that are separate issues

- **#2214 (third surface):** `torontoevent.net/fc/api/db_test.php` reports the *stocks* DB user with a 13-char password against the *favcreators* database → `Access denied`, `ok:false`. `.ca` holds the working favcreators credential (18 chars, `ok:true`). Config fix in `/fc/api/.env` on that host.
- **#2269 (security):** `db_test.php` is public and discloses DB host/user/db/password length/first 3 chars; `debug_paths.php` discloses absolute deploy paths.
- **#2270 (gate gap):** `tools/php52_compat_lint.py` has no rule for version-gated *methods*; proposed `->begin_transaction` rule (5.5) alongside the existing function/constant/syntax rules.

## Adjacent state at the same tick

- **PR #2268** (restores #2255 + #2265 reverted by bot merge `751ef720`): verified green, `MERGEABLE`/`CLEAN`, blob mapping byte-exact, nothing touched the four files since the merge — awaiting the owner's merge. `main` still stale at `c33c0782`; CLV run `49263198703` still printed `used 589 / limit 450`.
- Sheet: 0 diffs; coverage: 445/445 registry slugs in `done` (measured against the live registry, not the lagging static sweep).
