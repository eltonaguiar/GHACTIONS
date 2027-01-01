# batch 15 - forward-observations-ingest

- verdict: RED (run 53019150495, failure, 2026-12-31T18:43:06Z)
- evidence: latest/REVIEW.md quotes 4 verbatim runtime line(s) from the workflow's own newest run
- mechanism: The private credential dir already exists (FTP mkdir 550), the exposure checks are correctly 403, but the deployed read endpoint answers HTTP 500 because its DB connect is denied (1045 for '***'@'localhost'), and the step exits 1 on the unreachable endpoint..
