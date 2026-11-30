---
name: accessibility
description: >-
  Make a new or changed interface meet the practical WCAG checks a keyboard
  and a screen reader hit first. Use when adding UI, or when the user mentions
  accessibility, a11y, WCAG, screen readers, or keyboard use.
license: MIT
metadata:
  practices: [WCAG]
  reason: >-
    WCAG is the international baseline. The failures that block people are
    concentrated: no name, no keyboard path, and information that exists only as color.
  reason_ja: >-
    WCAG は国際的な基準。人を止める失敗は集中している。名前がない、キーボードで辿れない、色だけが情報を持っている。
  relates_to:
    - name: frontend-ui
      because: Accessibility is checked on the same controls the UI change adds.
    - name: color-contrast
      because: Contrast and color-as-the-only-signal are the visual half of the same checks.
    - name: accessibility-test
      because: The name and keyboard path need a test that fails on the next change.
---

# Accessibility

Apply this to the controls the change introduces or rewrites.

## Checks

1. Name: every control has an accessible name from a label, `aria-label` only when a visible label does not fit, or the text inside a button or link.
2. Keyboard: the control is reachable in order, operable without a pointer, and focus is visible. Do not remove the outline without a replacement.
3. State: a toggle, a selection, an error, and a busy state are exposed as state, not only as a color or an icon.
4. Dialogs and menus: focus moves in when they open and back when they close. Escape closes them when that is the platform behavior.
5. Images that carry meaning have a text alternative. Decorative images are hidden from assistive tech.

## Done when

You can complete the new path with a keyboard, and each control's name and state are available without seeing the screen.
