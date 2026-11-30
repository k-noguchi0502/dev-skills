---
name: data-table
description: >-
  Present tabular data as a real table with named columns, aligned values, and
  a keyboard path for each row. Use when adding a table, grid, sortable list,
  or admin index, or when the user mentions data tables.
license: MIT
metadata:
  practices: [accessible tables]
  reason: >-
    Tabular data has headers, alignment, and a way to operate each row without
    a pointer. A grid of divs drops all three.
  reason_ja: >-
    表のデータには見出し、揃え、ポインタなしで各行を操作する手段がある。div の格子はその三つを落とす。
  relates_to:
    - name: accessibility
      because: Column headers and row actions need names and a keyboard path.
    - name: interface-states
      because: A table has empty, loading, and error states that are not an empty grid.
    - name: internationalization
      because: Numbers, dates, and translated headers change width and alignment.
---

# Data table

Use a real table for tabular data. A card list is a separate layout for narrow widths, not a table with the headers removed.

## Steps

1. Header cells name each column, with `scope`, and the table has a caption or an accessible name.
2. Numbers, dates, and money align to the end and use tabular figures. Format them for the locale.
3. A sort control exposes `aria-sort`. Its name is the column, not "sort".
4. Row status is text or a named icon, not a color alone.
5. Row actions are buttons or links. Do not make the whole row a click target that has no keyboard name.
6. On a narrow viewport, scroll the table horizontally with a visible cue, or switch to a layout that still associates each value with its header. Do not squash columns until the text overlaps.
7. A sticky header does not cover the focused row.
8. Empty, loading, and error follow the interface-states skill. Paginate or virtualize a long list when you have measured it, not both by default.

## Done when

A keyboard user can read each column name, operate a row, and reach every value at a narrow width.
