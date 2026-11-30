---
name: interface-states
description: >-
  Design the loading, empty, error, and disabled states of a view, not only the
  populated one. Use when adding a screen, a list, a fetch, or when the user
  mentions skeletons, empty states, or error UI.
license: MIT
metadata:
  practices: [UI state coverage]
  reason: >-
    The populated screen is one of several states. Shipping only that state
    leaves loading, emptiness, and failure as unstyled accidents.
  reason_ja: >-
    データがある画面は、いくつかの状態のうちの一つ。それだけを出すと、読み込み中、空、失敗は体裁のない事故になる。
  relates_to:
    - name: frontend-ui
      because: Each state still needs a label, a keyboard path, and a layout that does not jump.
    - name: form-handling
      because: A form's error state has to keep the person's input and name the field.
    - name: accessibility
      because: A status that appears without navigation has to be a live region, not only a visual change.
---

# Interface states

For each new view, decide the populated, loading, empty, and error states before styling one of them.

## Steps

1. Loading reserves the space the result will take, with a skeleton or a fixed box, so the page does not jump. Say what is happening if the wait is long.
2. Empty says what belongs here and offers the one action that fills it. It is not a blank region and not the same view as an error.
3. Error says what failed and whether a retry helps. Keep the person's input. Do not put the only copy of the error in a toast that disappears.
4. A disabled control has a reason the person can find, not only a lower opacity.
5. Partial failure names which part failed. Do not replace a page of good data with one error.
6. A status that appears without navigation is a live region (`status` for polite updates, `alert` for a failure).
7. Do not show a spinner and an empty message for the same region at the same time.

## Done when

You can force loading, empty, and error, and each one says what happened and what the person can do, without moving the layout.
