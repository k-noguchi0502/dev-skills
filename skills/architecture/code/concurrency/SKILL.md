---
name: concurrency
description: >-
  Write concurrent and async code that avoids races, deadlocks, and lost
  updates: shared state ownership, timeouts, cancellation, and idempotency. Use
  when adding threads, async tasks, workers, queues, or concurrent writes to a
  shared resource.
license: MIT
metadata:
  practices: [ownership of shared state, timeouts and cancellation, idempotency]
  reason: >-
    Concurrency bugs pass tests and fail under load. Every runtime offers the
    same tools: clear ownership, locks or messages, timeouts, and idempotent work.
  reason_ja: >-
    並行処理のバグはテストを通り、負荷の下で失敗する。どの実行系にも同じ道具がある。明確な所有、ロックかメッセージ、タイムアウト、冪等な処理。
  relates_to:
    - name: error-handling
      because: Failures in background tasks must surface, not vanish.
    - name: flaky-test
      because: Races often appear first as flaky tests.
    - name: sql-query
      because: Database transactions and conditional updates handle concurrent writes.
    - name: background-job
      because: A worker is the usual place those idempotency and timeout rules land.
---

# Concurrency

## Steps

1. Name the shared state and its owner. Prefer giving each piece of state one owner and passing messages over sharing.
2. When sharing, protect it with the runtime's primitives (mutex, atomic, channel, actor). Hold locks briefly and in a consistent order.
3. Put a timeout on every wait for I/O, locks, and other tasks. Propagate cancellation.
4. Do not block an async event loop with CPU work or blocking I/O.
5. Collect errors from background tasks. A task whose failure nobody observes is a lost failure.
6. Make queue consumers and retried operations idempotent, since delivery is at least once.
7. Bound concurrency (pools, semaphores) so load cannot exhaust connections or memory.
8. Test with parallelism and, where available, a race detector.

## Done when

Shared state has an owner and protection, every wait has a timeout, and background failures are reported.
