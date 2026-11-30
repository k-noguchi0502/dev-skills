---
name: color-contrast
description: >-
  Check text, controls, and icons against WCAG 2.2 contrast ratios in every
  theme, and do not encode state by color alone. Use when choosing colors,
  adding a theme, or when the user mentions contrast, WCAG, or dark mode.
license: MIT
metadata:
  practices: [WCAG 2.2 contrast]
  reason: >-
    WCAG 2.2 contrast is a measured ratio, not an impression that it looks fine
    on the author's monitor. Text, controls, and icons fail quietly when the second theme is never checked.
  reason_ja: >-
    WCAG 2.2 のコントラストは測る比率であり、作者の画面で大丈夫そうに見える印象ではない。二つ目のテーマを見ないと、文字、操作、アイコンは静かに失敗する。
  relates_to:
    - name: accessibility
      because: Contrast is the visual half of the same change that needs a name and a keyboard path.
    - name: design-tokens
      because: A passing pair belongs in the token source so the next screen reuses it.
    - name: frontend-ui
      because: Color is not a substitute for a label or a visible text state.
---

# Color contrast

Check the pairs the change introduces, in every theme the product ships.

## Ratios (WCAG 2.2 AA)

- Text under 18pt, or under 14pt bold: 4.5:1 against its background (1.4.3).
- Large text, 18pt or 14pt bold and above: 3:1.
- A control boundary, a meaningful icon, and a focus indicator: 3:1 against the adjacent color (1.4.11).
- A placeholder is not a label. If hint text is visible, it still has to be readable. Disabled controls may be exempt, and they still have to be identifiable.

## Steps

1. Measure with the browser's contrast tool or an equivalent. Do not judge by eye on one monitor.
2. Check default, hover, and focus, and check the other theme.
3. State is never color alone (1.4.1). An error has text or a named icon, not only a red border.
4. Text on an image or a gradient needs a solid or a scrim that meets the ratio, not an average of the photo.
5. Record the pair in the token source.

## Done when

Each new text and control pair measures at or above the bar in both themes, and no state is conveyed only by color.
