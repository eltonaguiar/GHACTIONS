# FTP deploy timeouts on 2026-12-25: 50webs is live, GoDaddy is dead

**Tick:** T332 (2026-12-24 20:57 EST = 2026-12-25 01:57Z start)
**Queue state at tick start:** 0 open PRs (all of #2082/#2080/#2079/#2078/#1824 closed or merged), 1 open issue (#2576, the GHA failure digest).
**Unit:** adjudicate the digest's FTP-timeout entries against the live hosts; correct the previous "host-side transient outage" conclusion.
**Posted:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2576#issuecomment-8052838959

**Verdict:** 50webs FTP (`secrets.FTP_HOST`) was UP at the time the deploys to it failed; the GoDaddy
mirror host is genuinely unreachable. "FTP host down" is only true for torontoevent.net.

## Evidence 1 - 50webs session succeeded, same runner host, 14 s before a timeout

Run 51704795382 (`[torontoevent.net] Deploy Rise of the Claw`, runner `gx10-runner-4`), step
`Deploy to findtorontoevents.ca (50webs) via FTP`, verbatim:

```
2026-12-25T01:58:24.2269601Z  Connected (TLS)
2026-12-25T01:58:24.2286591Z  Deployed 67 files to findtorontoevents.ca (50webs)
```

Same secrets (`FTP_HOST` / `FTP_USERNAME_50WEBS` / `FTP_PASSWORD_50WEBS`) per
`.github/workflows/torontoevent-deploy-riseoftheclaw.yml:377-379`.

Run 51703864593 (`Deploy FindCryptoPairs to FTP`, runner `gx10-arm64-linux-3`, job 01:56:30Z -> 01:58:49Z),
same `FTP_HOST` (`.github/workflows/deploy-findcryptopairs-ftp.yml:41-42`), plain `ftplib.FTP` timeout=30:

```
2026-12-25T01:58:38.7086912Z Connecting to *** (***) attempt 1/3 timeout=30s...
2026-12-25T01:58:38.7089193Z *** FTP attempt 1 failed: timed out
...
2026-12-25T01:58:38.7090462Z *** FTP attempt 3 failed: timed out
```

Live probe from gx10 (192.168.2.52), 21:05 EST: plain `ftplib.FTP("findtorontoevents.ca", timeout=10)`
returned the Pure-FTPd welcome in 0.05 s; TCP 21 connect 0.01 s; bogus login answered `530` in ~6 s.

## Evidence 2 - GoDaddy host is dead

Same run 51704795382, step `Deploy to *** via FTP` (`FTPGODADDYHOST_TE_DOTNET`):

```
2026-12-25T01:58:12.9338135Z  *** FTP attempt 4/4 failed after 45.1s: FTP attempt 4/4 failed: category=connect_timeout phase=connect retryable=yes exc=TimeoutError code=None :: no TCP handshake - egress or host-side filtering, not
```

From both DESKTOP-081G9OH and gx10: `torontoevent.net` = 132.148.176.163 times out on TCP 21/80/443
(6-8 s each); `github.com:443` answers 0.02 s from gx10 (control).

## Not established

Why plain FTP to a live host times out while FTP_TLS succeeds: per-IP/concurrent-session throttling,
plain-FTP-specific filtering, or a slow accept that timeout=30 does not cover. No workflow was changed;
switching `deploy-findcryptopairs-ftp.yml` to `FTP_TLS` is the cheap test but is an owner call.

## Not done

- Did not merge or open any PR (none open).
- Did not reproduce with the real FTP credentials (not available to this seat; probes were anonymous/bogus-login only).
- Did not review the digest's other entries.
