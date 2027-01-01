# Verify audit3-ledger - 2027-01-01 (badge backlog, batch 23)

- Run: 53180793572 (newest run of this workflow, created 2027-01-01T18:29:39Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T18:30:24.1973960Z source generated_at=2027-01-01T17:07:10.738147+00:00 bytes=22657840 closed=3500
2027-01-01T18:31:51.3009458Z [APPLY] wrote 60 rows across 15 pairs.
2027-01-01T18:32:11.0068469Z coverage: audit3 scores 8,919 of 18,186 closed picks (49.0%). The other 9,267 are not in this ledger: the publishing dashboard reports 8,920 integrity-excluded and 10,118 auto-expired rows, and no surface scores any of them. Those cohorts overlap, so they do not sum to the gap — read them as reasons rows are missing, not as a partition. This run scores the canonical resolved view (sha256 99d54c4126bb…).
2027-01-01T18:32:30.1815572Z uploaded audit_dashboard/audit3.html -> /findtorontoevents.ca/audit3/index.html
```

## Mechanism

The ledger job fetched the live dashboard payload (22.6 MB, 3,500 closed rows), backfilled 60 OHLCV rows across 15 pairs, scored and wrote the ledger, then FTP-uploaded audit3/audit2 HTML and JSON surfaces.

## Caveat

Coverage is 49.0% (8,919 of 18,186 closed picks) per the run's own coverage line: the other 9,267 closed picks are not in this ledger, so a green badge here still means half the closed universe is unscored. The job also writes audit2/audit3 surfaces from that partial ledger.

## Next run must show

Coverage above 49% with a stated reason for the unscored half, and at least one non-zero proven/candidate count.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
