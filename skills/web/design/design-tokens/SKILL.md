---
name: design-tokens
description: >-
  Put color, space, type, and radius into semantic tokens so a component does
  not hardcode a theme. Use when adding colors, spacing, dark mode, a brand
  change, or when the user mentions design tokens, CSS variables, or theming.
license: MIT
metadata:
  practices: [design tokens, CSS custom properties]
  reason: >-
    Components that hardcode colors and spacing cannot share a theme, a dark
    mode, or a later brand change. One semantic token set is what makes the rest possible.
  reason_ja: >-
    色と余白を直書きした部品は、テーマもダークモードも、後からのブランド変更も共有できない。意味のあるトークンを一つに揃えることが、残りを可能にする。
  relates_to:
    - name: tailwind-css
      because: In a Tailwind project the same tokens live in @theme, not in a second palette.
    - name: color-contrast
      because: A token pair is only done when the contrast of that pair has been measured.
    - name: frontend-ui
      because: Tokens do not replace labels, keyboard use, or a layout that survives a longer string.
---

# Design tokens

## Steps

1. Find the token source the project already has (`@theme`, CSS variables, a token file). Add to it. Do not invent a second palette inside a component.
2. Components use semantic names: surface, text, border, accent, danger, and the space, radius, and font scales. Raw steps such as `blue-500` stay inside the token file.
3. Light and dark redefine the same names. Do not fork a component per theme.
4. Set `color-scheme` on the root so native controls match the theme. Apply the theme before first paint the way the project already does, so the page does not flash the other theme.
5. New spacing, type, and radius come from the existing scale. A one-off value is a missing token unless it is unique to one element.
6. Check each text and background pair in both themes with the color-contrast skill.

## Done when

A theme switch changes colors by swapping variables, and no new component hardcodes a color, a space, or a font the token file does not name.
