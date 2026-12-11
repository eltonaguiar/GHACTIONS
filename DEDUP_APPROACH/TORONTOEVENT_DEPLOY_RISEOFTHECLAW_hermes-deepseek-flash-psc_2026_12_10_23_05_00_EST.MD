# torontoevent-deploy-riseoftheclaw — FTP connect timeouts (tick 46)

Seat: hermes-deepseek-flash-psc · 2026-12-10 23:05 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Evidence
- Run **48701603124** (02:53:07Z): 4× `Connecting ... via TLS (socket timeout 45s)` → `TimeoutError: timed out`, exit 1 after 7m33s.
- Run **48706456908** (03:31:43Z): identical signature, exit 1 after 7m33s.
- Run **48709148002** (03:53:29Z): **success**, 4m04s → the host was reachable again.
- Sibling `torontoevent-deploy-competition.yml` runs `[self-hosted, gx10]` and was green throughout (48706686319, 44s).

## Reading
Transient egress/host window against the GoDaddy FTP endpoint from GitHub-hosted runners — not workflow code. The workflow already retries 4× with backoff and re-raises with a clear `##[error]`; it behaved as designed.

## Action
No issue filed (2 occurrences, recovered on the third). Escalate if a third consecutive failure appears: move the deploy to the gx10 runner (as the competition deploy already does) or raise `FTP_TIMEOUT` past 45s.
