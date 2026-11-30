---
name: visual-regression
description: >-
  Catch unintended visual change with a screenshot that is frozen against
  time, fonts, and animation. Use when the user asks for screenshot tests or
  visual regression, or when an existing snapshot fails.
license: MIT
metadata:
  practices: [visual regression testing]
  reason: >-
    A screenshot catches unintended visual change and also fails on clocks,
    fonts, and animation. It is worth having only when those sources of noise are frozen.
  reason_ja: >-
    スクリーンショットは意図しない見た目の変化を捕まえ、時計、書体、アニメーションでも落ちる。そのノイズを固定できるときだけ持つ価値がある。
  relates_to:
    - name: flaky-test
      because: A shot that fails on time or animation is a flaky test, not a reason to raise the threshold.
    - name: frontend-ui
      because: The snapshot is evidence of a layout. It does not replace the keyboard and label checks.
    - name: e2e-test
      because: A visual check belongs on a stable region, not on every journey.
---

# Visual regression

Add a screenshot when the user asks, or when the repository already has one. A spacing tweak does not justify a new screenshot suite.

## Steps

1. Snapshot the component or the region, not the whole application chrome, unless the change is the chrome.
2. Freeze the clock, the locale, the font, and the data. Mask avatars, relative times, and random ids.
3. Disable animation, or set reduced motion, so two captures of the same state match.
4. Set the viewport and the color scheme in the test. A dark-mode change needs its own shot.
5. Look at the image diff. Do not accept a mismatch you have not seen, and do not raise the threshold until real differences disappear.
6. If the shot fails on time, order, or animation, remove that source. Do not retry the job until it is green.

## Done when

The snapshot fails on an unintended visual change you can see, and it passes twice in a row without a retry.
