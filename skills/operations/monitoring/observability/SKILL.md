---
name: observability
description: >-
  Add a log, metric, or trace at the boundary where an operator must tell
  whether the change worked. Use when adding logging, metrics, tracing, or
  when a failure would be invisible in production.
license: MIT
metadata:
  practices: [OpenTelemetry]
  reason: >-
    OpenTelemetry is the cross-vendor model for logs, metrics, and traces.
    Without a signal at the boundary, a deployed change cannot be confirmed.
  reason_ja: >-
    OpenTelemetry はログ、メトリクス、トレースのベンダーをまたぐモデル。境界に信号がなければ、出した変更が効いたか確認できない。
  relates_to:
    - name: systematic-debug
      because: A production failure is an observation. The signal has to be able to confirm or kill a hypothesis.
    - name: error-handling
      because: The handler that translates an error is the place the cause is recorded.
---

# Observability

## Steps

1. Name the question an operator asks: did this operation succeed, how often, and for which caller. Do not add a signal that answers nothing.
2. Prefer the project's existing logger, meter, and tracer. Use OpenTelemetry names if the project has no local convention: a span around the operation, a counter for the outcome, a log on the failure path.
3. Include stable identifiers the operator can join: request, tenant, or job. Do not include secrets, tokens, raw credentials, or full personal payloads.
4. Log the failure once at the boundary that handles it, with the cause. Do not log the same error at every frame.
5. Say how you would tell the change worked in production, in one sentence, before calling the work done.

## Done when

A success and a forced failure produce different, joinable signals, and the log stays free of secrets.
