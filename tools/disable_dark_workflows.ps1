# Disable dark workflows that have no YAML on main (one-off cleanup).
# Keepers are intentionally NOT in this list:
#   prereg-denominator-guard (445436597) and workflow-pythonpath-guard (446234736)
# mermaid-test-deploy (416710543) and db-secret-scan (289640843) are already
# disabled_manually; re-disabling is harmless.
$repo = "eltonaguiar/findtorontoevents_antigravity.ca"
$ids = @(
  @{ id = 431352262; name = "ops-arm64-fleet-validation" },
  @{ id = 431323891; name = "ops-laptop-ssh-setup" },
  @{ id = 431343689; name = "ops-laptop-ssh-tunnel" },
  @{ id = 431344930; name = "ops-laptop-wsl-addkey" },
  @{ id = 431340497; name = "ops-laptop-wsl-probe" },
  @{ id = 445570241; name = "queue-probe-max" },
  @{ id = 445570237; name = "queue-probe-single" },
  @{ id = 416710543; name = "mermaid-test-deploy" },
  @{ id = 289640843; name = "db-secret-scan" }
)
$log = Join-Path $env:TEMP "disable_dark_workflows.log"
"$(Get-Date -Format o) starting" | Out-File $log -Encoding utf8
foreach ($w in $ids) {
  $out = & gh workflow disable $w.id --repo $repo 2>&1
  $rc = $LASTEXITCODE
  "$($w.name) id=$($w.id) rc=$rc $out" | Out-File $log -Append -Encoding utf8
  Write-Host "$($w.name) rc=$rc"
}
"done" | Out-File $log -Append -Encoding utf8
