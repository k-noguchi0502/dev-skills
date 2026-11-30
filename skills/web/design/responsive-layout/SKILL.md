---
name: responsive-layout
description: >-
  Lay out a screen so it reflows on a narrow viewport, at 200% zoom, and in
  both writing directions. Use when adding layout, breakpoints, a fixed bar, or
  when the user mentions responsive, mobile, RTL, or overflow.
license: MIT
metadata:
  practices: [responsive design, WCAG 2.2 reflow and target size]
  reason: >-
    A layout that only fits the width it was built at clips actions, overflows,
    and breaks when the language is longer or written right to left.
  reason_ja: >-
    作った幅にしか合わないレイアウトは、操作を欠き、はみ出し、言語が長くなるか右から左へ書かれると壊れる。
  relates_to:
    - name: frontend-ui
      because: A longer label and a keyboard path are part of the same layout check.
    - name: internationalization
      because: Translation length and writing direction are why logical properties exist.
    - name: web-performance
      because: A layout that jumps after fonts or images load fails CLS as well as the viewport.
---

# Responsive layout

## Steps

1. Build the narrow layout first, around 320px. Add a breakpoint only when the content needs it, using the project's existing breakpoints.
2. Use logical properties (`margin-inline`, `padding-block`, `inset-inline-start`) so a longer translation and a right-to-left script reflow instead of overflowing.
3. Let text wrap. Do not set a fixed width on a label or a button. Images use `max-width: 100%` and a reserved aspect ratio.
4. Touch targets are at least 24 by 24 CSS pixels, spaced so adjacent targets do not share that box (WCAG 2.5.8). Use the project's larger target if it has one.
5. At 200% zoom and at 320px, the reading flow reflows to one column without scrolling in two dimensions (1.4.10). A data table may scroll horizontally on purpose, with a visible cue.
6. Fixed and sticky bars use safe-area insets and do not cover the focused element (2.4.11).
7. Use a container query when the same component sits in a sidebar and in the main column. Use a viewport query for the page frame.

## Done when

The change is usable at 320px, at a wide window, and at 200% zoom, in both writing directions, without clipping the action.
