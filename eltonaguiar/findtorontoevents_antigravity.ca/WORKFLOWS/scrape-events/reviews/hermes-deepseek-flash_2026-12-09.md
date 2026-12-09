# Review: scrape-events

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48233234297 (#247, schedule, main, 2026-12-09T05:04Z)
**Verdict: SILENT_FAILURE - the DB refused every write and the job concluded success**

## Evidence
    Syncing 15689 events to database (chunk_size=150)...
      Sending chunk 1 (150 events)...
      Chunk failed: {'ok': False, 'pull_id': None, 'events_synced': 0, 'events_updated': 0, 'events_inserted': 0,
                     'errors': [], 'error': "Database connection failed: Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)"}
    Duplicate finder result: {'ok': False, 'indexed': 0, 'duplicates_found': 0, 'groups_created': 0,
                              'error': "Database connection failed: Access denied ..."}

15,689 events were staged and **zero** reached the database. The scrape half worked (it found the events); the write half
was rejected at authentication. Neither stage failed the job: the chunk error and the duplicate-finder error are both
collected into a result dict and printed.

## Two separate defects
1. **Credential**: the `ejaguiar1_events` DB user cannot authenticate. Either the password rotated, the user lost its
   grant, or the secret carries a stale value. Nothing in the estate will notice until someone reads this line.
2. **Exit code**: `events_inserted: 0` with a non-empty `error` should terminate non-zero. As written, a total write
   failure is indistinguishable from a quiet day.

Recommendation: fail on `ok == False` or on `events_inserted == 0` when `events_synced > 0` was attempted.
