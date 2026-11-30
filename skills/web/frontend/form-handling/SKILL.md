---
name: form-handling
description: >-
  Build web forms with labeled fields, client hints, server-side validation,
  clear errors, and safe resubmission. Use when adding or changing a form,
  sign-up flow, checkout, or settings page.
license: MIT
metadata:
  practices: [progressive enhancement, server-side validation]
  reason: >-
    Forms are where users give data and where most input bugs start. The same
    rules hold in every framework: label it, validate on the server, and keep the user's input on error.
  reason_ja: >-
    フォームは利用者がデータを渡す場所で、入力のバグの多くが始まる場所。どのフレームワークでも規則は同じ。ラベルを付け、サーバで検証し、エラー時に入力を残す。
  relates_to:
    - name: input-validation
      because: The server check is the real validation. Client checks are hints.
    - name: accessibility
      because: Labels, error association, and focus management are accessibility requirements.
    - name: csrf-protection
      because: Cookie-authenticated form posts need CSRF protection.
    - name: interface-copy
      because: Labels, errors, and the submit verb are the copy of the form.
---

# Form handling

## Steps

1. Every field has a visible `<label>` tied to it. Use the right input `type` and `autocomplete` value.
2. Use native constraints (`required`, `maxlength`, `pattern`) as hints, and validate the same rules on the server.
3. On error, keep the user's input, show the message next to the field, link it with `aria-describedby`, and move focus to a summary or the first invalid field.
4. Disable or debounce the submit control while a request is in flight, and make the server operation idempotent so a double submit does no harm.
5. After a successful POST, redirect or replace history so reload does not resubmit.
6. Do not put secrets or personal data in query strings.

## Done when

The form works by keyboard, errors are announced and fixable without retyping, and a double submit creates one result.
