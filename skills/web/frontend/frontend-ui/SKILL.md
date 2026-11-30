---
name: frontend-ui
description: >-
  Change a user interface so keyboard, labels, and text that can grow still
  work. Use when editing HTML, CSS, components, or client-rendered views.
license: MIT
metadata:
  practices: [resilient UI]
  reason: >-
    Interfaces are used on more than one browser, viewport, and language.
    A change that only fits the author's screen is not finished.
  reason_ja: >-
    画面は、作者のブラウザと幅と言語だけでは使われない。作者の画面にだけ合う変更は終わっていない。
  relates_to:
    - name: accessibility
      because: A new control needs a name, a keyboard path, and a visible focus state.
    - name: internationalization
      because: Copy that is longer than the source language has to fit without clipping the action.
    - name: typescript-change
      because: Typed component props still need the UI checks when the change renders something.
    - name: interface-states
      because: A screen that only renders the populated case is unfinished.
---

# Frontend UI

## Steps

1. Match the component and styling approach already in the file. Do not introduce a second design system.
2. Use a real control for a real action: button for an action, link for navigation. Do not put click handlers on a non-interactive element.
3. Every input has a visible label. Text does not convey state by color alone.
4. Check a narrow viewport and a keyboard-only pass through the new path: reach, activate, and see focus.
5. If the string is new, follow the internationalization skill instead of embedding a sentence that cannot be translated.

## Done when

The path works with the keyboard, the label is programmatically tied to the control, and the layout survives a longer string and a narrow width.
