---
name: overlay-ui
description: >-
  Open dialogs, popovers, and toasts with focus, a way to dismiss, and a
  message that survives the overlay. Use when adding a modal, menu, drawer, or
  toast, or when the user mentions dialogs, popovers, or notifications.
license: MIT
metadata:
  practices: [modal focus, live regions]
  reason: >-
    Dialogs, popovers, and toasts borrow the keyboard and the screen. Without
    focus rules and a way out, they trap people or hide the only copy of an error.
  reason_ja: >-
    ダイアログ、ポップオーバー、トーストはキーボードと画面を借りる。フォーカスの規則と閉じる経路がないと、人を閉じ込め、エラーの唯一の文を隠す。
  relates_to:
    - name: accessibility
      because: Focus in, focus back, and an accessible name are the dialog requirements.
    - name: frontend-ui
      because: An overlay is still a control with a keyboard path, not a positioned div.
    - name: interface-copy
      because: The title, the action, and the toast use the same verbs as the rest of the flow.
---

# Overlay UI

Use the lightest layer that fits. A toast is not a dialog. A disclosure is not a modal.

## Steps

1. A modal uses the native `dialog` or the project's dialog. Focus moves inside on open and back to the trigger on close. The rest of the page is inert. Escape and a visible close control dismiss it.
2. Name the dialog from its heading or another accessible name.
3. A non-modal popover closes on Escape and on an outside activation, and it does not trap focus.
4. A toast uses a live region. It does not take focus. A person can pause its timeout. An error they must act on is not only a toast.
5. Do not open a modal on load for a decision the person has not started, and do not stack a second dialog on the first.
6. If you lock scroll, restore the scroll position on close. A sticky layer does not cover the focused element.
7. Use the project's component. Do not write a focus trap by hand when that component exists.

## Done when

The overlay opens and closes from the keyboard, focus returns, and the message is still available after a toast would have gone.
