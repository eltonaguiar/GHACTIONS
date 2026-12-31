# Badge batch 7 - deploy-fte-integrations - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52245065011 (newest completed on main; conclusion success, push, created 2026-12-28T07:07:15Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow deploy-fte-integrations.yml --branch main`; log read with `gh run view 52245065011 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-28T07:08:59.0250931Z Uploaded integrations/index.html (50058B) -> findtorontoevents.ca/integrations/
```

## Mechanism

The FTP deploy step connected, stored integrations/index.html (50,058 B) at findtorontoevents.ca/integrations/ and the script printed the upload with its byte size. Green badge matches a real side effect.

## Next run must show

Nothing required; if the FTP host stalls again the retry wrapper should still print the upload line before the step ends.
