---
name: web-typography
description: >-
  Set type from the project's scale, with a readable measure, real heading
  levels, and font loading that does not shift the page. Use when choosing
  fonts, sizes, or line length, or when the user mentions typography or webfonts.
license: MIT
metadata:
  practices: [web typography, WCAG resize text]
  reason: >-
    Type is the interface for most of a product. Arbitrary sizes, a third font,
    and a layout shift when the webfont arrives are the usual signs it was not designed.
  reason_ja: >-
    文字組は製品の大部分の界面である。任意のサイズ、三番目の書体、ウェブフォント到着時のずれは、設計されていない印。
  relates_to:
    - name: frontend-ui
      because: Type still has to survive a longer string and a larger default font size.
    - name: web-performance
      because: An unreserved webfont is a common source of layout shift.
    - name: internationalization
      because: Line length and font stacks have to hold a script other than the one you designed in.
---

# Web typography

## Steps

1. Use the project's type scale and its one or two families. A new size or a third family is a missing role, not a local override.
2. Set body size in `rem` so the reader's default font size applies (WCAG 1.4.4). Do not lock reading text in `px`.
3. Long text stays near 60 to 75 characters wide. Labels can be shorter. Do not justify paragraphs.
4. Body line-height is about 1.5. Headings are tighter. Heading levels follow the document outline. Do not skip a level to get a size.
5. Load the weights you actually use. Use `font-display: swap`, or the project's strategy, with a fallback of similar metrics so the first paint does not jump. Preload only the face used above the fold.
6. Columns of numbers, timers, and prices use tabular figures.
7. Links in running text are underlined, not identified by color alone.
8. All caps is for a short label, with tracking, never for a sentence.

## Done when

Text uses the scale, wraps inside a readable measure, survives a larger default font, and does not shift when the webfont arrives.
