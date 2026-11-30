---
name: css-cascade
description: >-
  Write CSS with logical properties and a cascade order you chose, without a
  specificity fight. Use when editing stylesheets, adding overrides, or when
  the user mentions CSS, specificity, or !important.
license: MIT
metadata:
  practices: [CSS cascade layers, logical properties]
  reason: >-
    Handwritten CSS fails in predictable ways: a specificity fight, an unlayered
    rule that beats the utilities, and physical properties that break in the other writing direction.
  reason_ja: >-
    手書きの CSS が失敗する形は決まっている。詳細度で押し合い、レイヤに入っていない規則がユーティリティに勝ち、物理プロパティがもう一方の書字方向で壊れる。
  relates_to:
    - name: tailwind-css
      because: When Tailwind is the styling system, utilities and @theme replace handwritten overrides.
    - name: design-tokens
      because: Values that vary by theme belong in tokens, not in a new rule per component.
    - name: responsive-layout
      because: Logical properties are what let the same CSS reflow for the other writing direction.
---

# CSS cascade

If the project styles with Tailwind, follow the Tailwind skill for class names and tokens. Use this skill for handwritten CSS and for the cascade rules that still apply.

## Steps

1. Stay with the styling approach the file already uses. Do not add a second system.
2. Prefer one class over a long selector, and a custom property over a copied declaration. Do not raise specificity to win, and do not add `!important` or an ID selector.
3. Put author CSS in the project's cascade layer. Unlayered CSS beats layered CSS, including Tailwind utilities, so a fix in a plain stylesheet overrides the design system.
4. Use logical properties (`margin-inline`, `padding-block`, `inset-inline-start`) instead of left and right.
5. Theme changes go through tokens. Do not add a `prefers-color-scheme` block in each component.
6. A variation is a class or a data attribute, not a style attribute with a raw color.

## Done when

The new rule is meant to lose to a later component class, it works in both writing directions, and it adds no `!important` and no ID selector.
