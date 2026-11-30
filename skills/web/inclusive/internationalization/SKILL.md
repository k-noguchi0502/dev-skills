---
name: internationalization
description: >-
  Put user-visible text in the project's message catalog and format dates,
  numbers, and plurals for the reader's locale. Use when adding copy, formats,
  or locale behavior, or when the user mentions i18n, l10n, or translation.
license: MIT
metadata:
  practices: [message catalogs]
  reason: >-
    A product that leaves one region still has to format dates, plurals, and
    sentence order for readers it does not share a language with.
  reason_ja: >-
    一つの地域を出た製品は、日付、複数形、語順を、作者と言語を共有しない読み手向けに整形する必要がある。
  relates_to:
    - name: frontend-ui
      because: Translated text is longer or shorter, and the layout has to hold the action.
    - name: api-contract
      because: Machine codes stay stable. Translated sentences are content, not the contract clients branch on.
    - name: responsive-layout
      because: A longer translation and a right-to-left script need logical properties and a layout that reflows.
    - name: time-handling
      because: Display converts an instant into the reader's zone. Storage does not.
---

# Internationalization

## Steps

1. Use the message catalog the repository already has. If it has none and the product is single-locale by decision, keep the string in one place and do not invent a framework for one label.
2. Do not concatenate translated fragments. Pass values into a whole message so word order can change.
3. Plurals go through the catalog's plural form. Do not append `s`.
4. Format dates, times, numbers, and currencies with the locale formatter. Store instants in UTC and render in the reader's zone.
5. Do not put a translated sentence in an API error code or a log field that operators match on.

## Done when

A second locale can reorder the sentence and change the plural without a code change, or you have recorded that the product is intentionally single-locale.
