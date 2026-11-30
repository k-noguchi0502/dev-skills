---
name: ci-failure
description: >-
  Diagnose a failed continuous-integration check from its log, reproduce the
  same command locally, and fix the cause. Use when a workflow, pipeline, or
  check is red, flaky, or failing only in CI.
license: MIT
metadata:
  practices: [continuous integration]
  reason: >-
    A red check is the shared signal that a change is not ready. Reading the
    failing command beats rerunning the whole pipeline and hoping.
  reason_ja: >-
    赤いチェックは、変更がまだ出せないという共通の合図。パイプライン全体を当てずっぽうに再実行するより、失敗したコマンドを読む。
  relates_to:
    - name: systematic-debug
      because: The log is the observation. The hypothesis still has to predict the next one.
    - name: test-design
      because: A failure that only appears in CI is often an unstated assumption the test never fixed.
---

# CI failure

## Steps

1. Open the first failed job, not the last noisy one. Copy the command and the error line.
2. Classify it: compile or type error, test assertion, missing dependency or secret, environment difference, or timeout.
3. Reproduce that command locally with the same arguments. If it passes locally, write down the one difference you can actually check: version, working directory, environment variable, service, or clock.
4. Fix the cause. Do not disable the check, raise the timeout without evidence, or mark the test skipped to get green.
5. Rerun the failed job. If it was flaky, find the shared state or the race and fix that before rerunning until green.

## Done when

The same job is green for a reason you can point at in the diff.
