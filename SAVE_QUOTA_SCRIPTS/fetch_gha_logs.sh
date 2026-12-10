#!/usr/bin/env bash
# fetch_gha_logs.sh — pull recent GitHub Actions logs with the smallest number of API calls.
#
# Budget model: one `gh api` call lists 100 runs; `--log-failed` costs one call per run and
# returns only failed steps (much smaller than a full --log zip). A per-run cache means a
# second invocation downloads nothing.
#
# Usage:
#   ./fetch_gha_logs.sh [owner/repo] [limit=10] [failed|full|annotations]
#   REPO=owner/repo LIMIT=20 MODE=failed ./fetch_gha_logs.sh
#
# Output: ./gha-logs/ (stable directory, so the cache actually hits across runs)
#           runs.json            one JSON object per run
#           summary.tsv          run_id, conclusion, branch, sha, workflow, created_at
#           <run-id>-failed.log  failed steps only
#           <run-id>-annotations.json  structured errors (1 call per failed job)
#
# Fixes vs the version this was based on:
#   1. `gh api --cache` needs a DURATION WITH A UNIT ("3600s"); bare "3600" is rejected by
#      gh 2.45 and, with `set -e`, killed the whole script after 2 calls.
#   2. runs.json is a STREAM of objects; the loop must read `jq -c '.'` per line, not
#      `jq '.[]'` (which yielded object VALUES and mispaired run_id/conclusion).
#   3. `failed` mode actually filters now: it does not fetch --log-failed for successes.
#   4. Output dir is stable, so `[[ -s $f ]]` caching works on re-runs.
set -euo pipefail

REPO="${1:-${REPO:-$(gh repo view --json nameWithOwner --jq .nameWithOwner 2>/dev/null || true)}}"
LIMIT="${2:-${LIMIT:-10}}"
MODE="${3:-${MODE:-failed}}"
OUT="${OUT:-gha-logs}"
mkdir -p "$OUT"

[[ -n "$REPO" ]] || { echo "ERROR: no repo. Pass owner/repo or run inside a git repo with a GitHub remote." >&2; exit 1; }
gh auth status >/dev/null 2>&1 || { echo "ERROR: run 'gh auth login' first (unauthenticated = 60 req/h)." >&2; exit 1; }
command -v jq >/dev/null || { echo "ERROR: jq is required." >&2; exit 1; }

echo "== rate limit (1 call) =="
gh api rate_limit --jq '"core=\(.resources.core.remaining)/\(.resources.core.limit) reset=\(.resources.core.reset|todate)"' || true

echo "== list $LIMIT runs for $REPO (1 call) =="
gh api --cache 3600s "repos/$REPO/actions/runs?per_page=$LIMIT" \
  --jq '.workflow_runs[] | {id, name, head_branch, head_sha: .head_sha[0:7], status, conclusion, created_at, event}' \
  > "$OUT/runs.json"

{ printf 'run_id\tconclusion\tbranch\tsha\tworkflow\tcreated_at\n'
  jq -r '[.id, (.conclusion // .status), .head_branch, .head_sha, .name, .created_at] | @tsv' "$OUT/runs.json"
} | tee "$OUT/summary.tsv"

echo "== fetch (mode=$MODE) =="
fetched=0; skipped=0; nocache=0
while IFS= read -r run; do
  run_id=$(jq -r '.id' <<<"$run")
  concl=$(jq -r '.conclusion // .status' <<<"$run")

  case "$MODE" in
    failed)
      case "$concl" in
        failure|timed_out|cancelled|startup_failure) : ;;
        *) skipped=$((skipped+1)); continue ;;
      esac
      f="$OUT/${run_id}-failed.log"
      if [[ -s "$f" ]]; then echo "  skip $run_id (cached)"; skipped=$((skipped+1)); continue; fi
      # gh exits 0 with EMPTY output for a cancelled run that has no failed steps.
      # Writing that empty file would look cached (`-s` is false, so it refetches) and
      # would report a fetch that produced no evidence. Write a marker instead.
      tmp="$f.part"
      if gh run view "$run_id" --repo "$REPO" --log-failed > "$tmp" 2>/dev/null && [[ -s "$tmp" ]]; then
        mv "$tmp" "$f"; fetched=$((fetched+1))
        grep -m 5 '##\[error\]' "$f" | sed "s/^/    [$run_id] /" || true
      else
        rm -f "$tmp"
        echo "(no failed steps returned by gh for run $run_id)" > "$f"
        nocache=$((nocache+1))
      fi
      ;;
    full)
      f="$OUT/${run_id}.log"
      if [[ -s "$f" ]]; then echo "  skip $run_id (cached)"; skipped=$((skipped+1)); continue; fi
      gh run view "$run_id" --repo "$REPO" --log > "$f" 2>/dev/null || true
      fetched=$((fetched+1))
      ;;
    annotations)
      gh api --cache 3600s "repos/$REPO/actions/runs/$run_id/jobs?per_page=100" \
        --jq '.jobs[] | select(.conclusion=="failure") | .id' | while read -r job_id; do
        out="$OUT/${run_id}-job-${job_id}-annotations.json"
        [[ -s "$out" ]] && continue
        gh api "repos/$REPO/check-runs/$job_id/annotations?per_page=100" > "$out" || true
        echo "  annotations run=$run_id job=$job_id"
      done
      ;;
    *) echo "ERROR: MODE must be failed|full|annotations" >&2; exit 1 ;;
  esac
done < <(jq -c '.' "$OUT/runs.json")

echo "== done: fetched=$fetched skipped=$skipped no-failed-steps=$nocache -> $OUT/ =="
