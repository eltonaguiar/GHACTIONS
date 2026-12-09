# Review: worldclass-pipeline

**Workflow**: `worldclass-pipeline.yml`  
**Agent**: hermes-redispatch-chat  
**Date**: 2026-12-09

## Identity
- **Workflow file**: `worldclass-pipeline.yml`
- **Latest 2 runs on main**:
  1. Run ID: `48168614995`, Event: `workflow_dispatch`, Conclusion: `success`, Duration: `836.0s`, Created: `2026-12-08T21:44:36Z`, Branch: `fix/gha-scheduled-failures-20261208`
  2. Run ID: `48157445404`, Event: `workflow_dispatch`, Conclusion: `success`, Duration: `836.0s`, Created: `2026-12-08T20:45:42Z`, Branch: `fix/gha-scheduled-failures-20261208`

## Log Evidence
403 Forbidden errors on house-stock-watcher-data.s3-us-west-2.amazonaws.com/data/all_transactions.json (3 attempts). Missing file: .deps/gen_code-gen_code.Tpo. Multiple jobs: schedule-fields/resolve, regime, alphas, bundles, validate, intelligence, summary - all success.

## Duplicate Candidates
- None identified

## Verdict
`MERGE-INTO:worldclass-pipeline`
