# forward-observations-ingest - badge re-evidencing (batch 15, 2026-12-31)

- **Verdict:** RED
- run: 53019150495 (schedule, main, failure, 2026-12-31T18:43:06Z)
- workflow: .github/workflows/forward-observations-ingest.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T19:24:13.8474565Z mkdir: Access failed: 550 Can't create directory: File exists (.fwd-db-private)
2026-12-31T19:24:14.5110190Z credential exposure .fwd-db-private/credentials.php: HTTP 403
2026-12-31T19:24:15.0631555Z read endpoint ping: HTTP 500
2026-12-31T19:24:15.0658411Z {"error":"connect failed: Access denied for user '***'@'localhost' (using password: YES)"}::error::read endpoint unreachable (HTTP 500)
```

## Mechanism

The private credential dir already exists (FTP mkdir 550), the exposure checks are correctly 403, but the deployed read endpoint answers HTTP 500 because its DB connect is denied (1045 for '***'@'localhost'), and the step exits 1 on the unreachable endpoint.

## Next run must show

next run must show read endpoint ping HTTP 200 and no "connect failed: Access denied" behind it - i.e. the endpoint's DB credentials accepted from the host.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
