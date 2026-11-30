---
name: background-job
description: >-
  Move slow or retryable work out of the request into an idempotent worker
  with a visible failure. Use when adding a queue, worker, cron, email send,
  or export, when a request waits on work the user does not need inline, or
  when a database change must publish a message.
license: MIT
metadata:
  practices: [at-least-once delivery, idempotent handlers]
  reason: >-
    Work that outlives the request will run twice and will fail after the user
    is gone. The handler has to be idempotent, bounded, and visible when it stops.
  reason_ja: >-
    リクエストより長く生きる処理は二度走り、利用者が去った後に失敗する。ハンドラは冪等で、上限があり、止まったときに見える必要がある。
  relates_to:
    - name: concurrency
      because: A worker is concurrent code. The same ownership, timeout, and idempotency rules apply.
    - name: error-handling
      because: A permanent failure has to surface to an operator, not vanish in the worker.
    - name: observability
      because: The outcome needs a status, a log, or a metric someone already watches.
    - name: personal-data
      because: The payload should carry an id, not a copy of the person's data.
    - name: sql-query
      because: An outbox row is written in the same transaction as the change it announces.
---

# Background job

Do slow or retryable work outside the request. The request records the intent and returns a status the caller can check.

## Steps

1. Use the queue or worker the project already has. Pass ids and the operation. Do not pass a copy of the record, or personal data the worker can load itself.
2. Treat delivery as at least once. The handler is idempotent: a second run with the same id does not send, charge, or write twice.
3. When the effect must happen only if the database change commits, write the intent in that same transaction and let the worker publish it. Do not send from the request after the commit, and do not commit after a send that can still fail.
4. Retry only failures you have classified as transient, with the project's limit and backoff. A permanent failure goes to a dead letter an operator can see.
5. Bound the fan-out. A loop that enqueues one job per row has a cap and a way to resume.
6. Set a timeout. A job that cannot finish releases its claim so another worker can take it, or it stops for good.
7. The outcome is visible: a status on the record, or a log and metric the project already uses. A failure that exists only in a worker console is not visible.

## Done when

Running the handler twice produces one effect, a forced permanent failure is visible, and the request that enqueued the job did not wait for the work.
