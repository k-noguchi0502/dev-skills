---
name: error-handling
description: >-
  Handle a failure at the boundary that can act on it, and keep the cause for
  the caller. Use when adding error returns, exceptions, retries, or when a
  failure is logged and then ignored.
license: MIT
metadata:
  practices: [boundary error handling]
  reason: >-
    Every stack has a way to stop a failure. The shared mistake is catching it
    where nothing useful can be done and dropping the cause.
  reason_ja: >-
    どの基盤にも失敗を止める手段がある。共通の失敗は、何もできない場所で捕捉し、原因を捨てること。
  relates_to:
    - name: api-contract
      because: A caller needs a stable meaning, not the inner exception text.
    - name: observability
      because: The boundary that handles the error is where the log or trace must carry the cause.
---

# Error handling

## Steps

1. Find the boundary that can do something: retry a known transient call, return a caller-visible error, or stop the operation. Do not catch a failure in the middle only to log it and continue.
2. Preserve the cause. Wrap with context that says what you were doing. Do not replace the chain with a new string that drops the original.
3. Retry only a failure you have classified as transient, with a limit and a backoff the project already uses. Do not retry a validation error or a conflict.
4. At a process or request boundary, translate the failure into the contract the caller already understands. Keep internal detail in the log, not in the client payload.
5. Do not use an empty catch, a bare `except`, or a discarded error return to get the code to compile.

## Done when

A forced failure is visible to the caller that can act, and the cause is still available to the operator.
