---
name: flaky-test
description: >-
  Find and fix the cause of a test that passes and fails without code changes:
  timing, order, shared state, time, randomness, or the network. Use when a
  test is intermittent, retried to green, or fails only in CI or in parallel.
license: MIT
metadata:
  practices: [test isolation, deterministic tests]
  reason: >-
    Flaky tests teach teams to ignore red builds. The causes are a short,
    well-known list, so they can be found instead of retried.
  reason_ja: >-
    不安定なテストは、チームに赤いビルドを無視する習慣をつける。原因はよく知られた短い一覧にあるので、再実行ではなく特定できる。
  relates_to:
    - name: ci-failure
      because: A flaky failure is first seen as a red check.
    - name: e2e-test
      because: End-to-end suites are the most common source of flakiness.
    - name: concurrency
      because: Races in the code under test show up as flaky tests.
---

# Flaky test

## Steps

1. Reproduce: run the test in a loop, in random order, and in parallel, until it fails. Record the seed or order.
2. Check the usual causes in order:
   - Waiting on time instead of a condition.
   - State shared between tests (database rows, files, globals, caches) or dependence on test order.
   - Real clock, time zone, or date boundaries.
   - Unseeded randomness.
   - Real network or external services.
   - A race in the code under test.
3. Fix the cause: wait on conditions, isolate data, inject the clock, seed randomness, fake the external service, or fix the race.
4. Do not add retries or longer timeouts as the fix. Quarantine only with an owner and a ticket.
5. Rerun the loop to confirm.

## Done when

The test passes in a repeated, shuffled, parallel run, and the commit names the cause.
