---
name: e2e-test
description: >-
  Write a few end-to-end browser or API tests for critical user journeys with
  stable selectors and no fixed sleeps. Use when adding Playwright, Cypress, or
  Selenium tests, or covering a user flow across services.
license: MIT
metadata:
  practices: [user-facing locators, test pyramid top layer]
  reason: >-
    End-to-end tests catch integration failures nothing else sees, but they are
    slow and flaky when overused. A few journeys with stable locators give the value without the cost.
  reason_ja: >-
    E2E テストは他では見えない統合の失敗を捕まえるが、使いすぎると遅く不安定になる。安定したロケータで少数の導線を守れば、コストなしに価値が得られる。
  relates_to:
    - name: test-design
      because: Most cases belong in faster layers. E2E covers the journey.
    - name: flaky-test
      because: Timing and shared data are the usual sources of E2E flakiness.
    - name: accessibility
      because: Role and label locators double as accessibility checks.
    - name: playwright-cli
      because: Browser steps for a journey can be driven with the Playwright team's CLI.
---

# End-to-end test

## Steps

1. Pick a critical journey (sign in, checkout, core create flow). Do not repeat unit-level edge cases here.
2. Locate elements by role, label, or visible text, or a dedicated test ID. Not by CSS structure or XPath position.
3. Wait for conditions, not time: use the framework's auto-waiting assertions. Never add fixed sleeps.
4. Create the data each test needs through an API or fixture, and isolate it (unique names, per-test accounts).
5. Assert what the user sees or what the API returns, not internal state.
6. Capture traces, screenshots, or videos on failure.
7. Run it in CI against the same build that will ship.

## Done when

The journey passes repeatedly in CI, fails when the feature breaks, and uses no fixed sleeps or brittle selectors.
