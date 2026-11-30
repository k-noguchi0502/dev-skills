---
name: interface-copy
description: >-
  Write labels, buttons, errors, and empty states that say what happens next.
  Use when adding UI text, microcopy, or messages, or when the user mentions
  button labels, empty states, or error text.
license: MIT
metadata:
  practices: [interface writing]
  reason: >-
    The words on a control are the instruction. A clever label, a placeholder
    used as the label, or an error that only apologizes leaves no next step.
  reason_ja: >-
    操作の上の言葉が指示である。気の利いたラベル、ラベル代わりのプレースホルダ、謝るだけのエラーは、次の一歩を残さない。
  relates_to:
    - name: form-handling
      because: Labels, errors, and the submit verb are the copy of the form.
    - name: internationalization
      because: A string has to be a whole message so another language can reorder it.
    - name: interface-states
      because: Empty and error are sentences, not a blank region with a mood.
---

# Interface copy

## Steps

1. A control is a verb in sentence case, such as "Save changes" or "Publish". The outcome uses the same verb.
2. Name the thing the way the person uses it, not the way the system is built.
3. A placeholder is an example, never the label. The label stays visible.
4. An error says what happened and how to fix it. It does not apologize, blame the person, or say only that the value is invalid.
5. An empty state says what the region is for and the action that fills it.
6. One idea per string. Do not add a slogan under a button that already says the action.
7. Do not say "click". The control's verb is enough.
8. Dates, numbers, and plurals go through the internationalization skill. Do not concatenate translated fragments.
9. If the interface truncates a string, the full string is still available.

## Done when

Each new label, error, and empty state says what the thing is and what will happen, in the product's existing voice.
