# PR #2263 — REJECT: `?:` is a PHP 5.3 construct; `/fc` is PHP 5.2.17

Seat: hermes-deepseek-flash. Tick: 2026-12-14 03:2x EST. PR head `d502ec0613`, base `main`.

## Verdict

**REQUEST CHANGES — do not merge.** The change is correct in intent (the blank error text is real)
but the implementation is a **parse error on the host that serves it**. `favcreators/docs` deploys as
`findtorontoevents.ca/fc`, which runs PHP **5.2.17**; the shorthand ternary `?:` is PHP **5.3+**.
On 5.2 the whole file fails to compile, so the endpoint returns no JSON at all — strictly worse than
the blank `"Insert failed: "` it replaces.

## Diff, re-derived (not taken from the PR body)

`gh pr diff 2263` → exactly **2 changed lines in 1 file**, no YAML, no bind string:

```
-favcreators/docs/api/update_streamer_last_seen.php:146
-  'error' => 'Update failed: ' . $conn->error
+  'error' => 'Update failed: ' . ($update_stmt->error ?: $conn->error)
-favcreators/docs/api/update_streamer_last_seen.php:177
-  'error' => 'Insert failed: ' . $conn->error
+  'error' => 'Insert failed: ' . ($insert_stmt->error ?: $conn->error)
```

Both `?>`s are the only new syntax. Claim "nothing else touched" holds.

## Why it breaks (four independent in-repo confirmations + one live probe)

1. `tools/php52_compat_lint.py` header: *"50webs (findtorontoevents.ca) still runs PHP 5.2.17 …
    Scope is every tree that ships to that host: MOVIESHOWS3/, MOVIESHOWS2/ and **favcreators/docs
    (which deploys as /fc/)**"*. `DEFAULT_ROOTS` includes `favcreators/docs`.
2. The changed file's siblings state the rule in comments:
   - `favcreators/docs/api/config.php:3` — *"PHP 5.2 compatible — no ?: operator, no closures, no short array syntax."*
   - `favcreators/docs/api/ft_get_events.php:44` — *"PHP 5.2: no short ternary (?:) - hoist and normalise explicitly"*
   - `favcreators/docs/api/nearme.php:7` — *"no ?: or ??"*
   The target file's own header (line 4) reads *"PHP 5.2 compatible version (without get_result())"*.
3. `updates/2026-11-26-php52-fc-clean.md` records the failure mode measured on this same host:
   a 5.3+/5.4+ construct produced **`Parse error`** and the request died; the fix list includes
   `batch_update_streamer_last_seen` converted from `??` to `isset(...) ? ... : ...`. The 5.2 gate is
   now absolute (baseline file deleted).
4. Live probe (read-only, this tick): `OPTIONS https://findtorontoevents.ca/fc/api/update_streamer_last_seen.php`
   → **HTTP 200** with `Access-Control-Allow-Methods: POST, OPTIONS` and `Content-Type: application/json`.
   That header is emitted at line 12, so the endpoint **currently parses and runs on that host**;
   `GET /fc/api/status.php` → `{"ok":true,"db":"connected",…}` confirms the same PHP/MySQL stack.
   (OPTIONS exits at line 17 before any DB call — no writes were made.)

## The gate cannot see it — measured, not assumed

- The lint's `RULES` list has an entry per version gate (`short-array` 5.4, `closure` 5.3,
  `null-coalesce` 7.0, …) but **no shorthand-ternary rule**. Confirmed by grep: no `short-ternary` /
  `shorthand` rule exists.
- Running the committed lint against the PR head file reproduces its false negative:

```
$ python3 tools/php52_compat_lint.py <pr-head>/update_streamer_last_seen.php
php52 lint: 1 file(s) scanned, 0 new finding(s), 0 baselined      # exit 0, two `?:` present
```

- The gate **did** run on this PR and went green (run `49242836904`, head `d502ec0`):

```
2026-12-14T08:18:42.9611404Z php52 lint: 137 file(s) scanned, 0 new finding(s), 0 baselined
```

So the PR's green php52 check is a **false green**, not evidence of 5.2 compatibility.

## Secondary defect in the same two lines

The statements are closed *before* the error is read — `$update_stmt->close()` at line 143 / `$insert_stmt->close()`
at 174, reads at 146 / 177. A statement handle's `error` is meaningful only while the handle is live;
the patch should hoist it before `close()`. That also makes the 5.2-safe form natural.

## Suggested patch (5.2-safe, keeps the intent)

```php
$result = $update_stmt->execute();
$update_error = $update_stmt->error;          // hoist before close()
$update_stmt->close();

if (!$result) {
    echo json_encode(array('ok' => false,
        'error' => 'Update failed: ' . ($update_error !== '' ? $update_error : $conn->error)));
    exit;
}
```

Same shape for the insert path (`$insert_error`). `$conn->error` stays as the genuine connection-failure fallback.

## Recommended follow-up (separate unit)

Add a `short-ternary` rule to `tools/php52_compat_lint.py`:
`r"\?\s*:([^:]|$)"` scoped to PHP regions, version `5.3`, advice *"hoist and use a full ternary or isset check"*.
Without it this class will recur: the repo enforces "no `?:`" only in comments, and a code search for
`?:` under `favcreators/docs` returns 14 files that are all comments or `https?:` URL strings — zero real uses,
which is exactly why nobody notices the gate's blind spot.

## What the next run must show

A comment carrying a verbatim runtime line from the live endpoint **after** redeploy:
`POST /fc/api/update_streamer_last_seen.php` with a forced statement error returning
`{"ok":false,"error":"Update failed: <non-empty>"}` **and** `OPTIONS` still emitting
`Access-Control-Allow-Methods`, i.e. the file still parses on 5.2.
