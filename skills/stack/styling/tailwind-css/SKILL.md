---
name: tailwind-css
description: >-
  Style with Tailwind CSS v4 using its CSS-first configuration: tokens in
  @theme, complete class names the scanner can find, variants instead of
  custom CSS, and component variants that do not fight each other. Use when the
  repo depends on tailwindcss, a stylesheet has @import "tailwindcss" or
  @tailwind directives, or the user mentions Tailwind, utility classes, or
  design tokens.
license: MIT
metadata:
  practices: [Tailwind CSS v4.3, CSS cascade layers]
  reason: >-
    Tailwind v4 moved configuration from tailwind.config.js into CSS, and agents
    trained on v3 still write the old file and old syntax. The most common
    failures are classes built from string fragments, which the scanner never
    sees, and arbitrary values where a theme token should be.
  reason_ja: >-
    Tailwind v4 は設定を tailwind.config.js から CSS へ移したが、v3 で学んだエージェントはまだ古いファイルと古い書き方を出す。よくある失敗は、文字列の断片から組み立てたクラス（スキャナが見つけられない）と、テーマのトークンを使うべき所での任意値。
  relates_to:
    - name: frontend-ui
      because: Tailwind is the styling layer of the interface change, not a replacement for its states.
    - name: accessibility
      because: Focus rings, contrast, and motion preferences are expressed as Tailwind variants.
    - name: web-performance
      because: The generated CSS size and render cost are part of the page budget.
    - name: design-tokens
      because: Utility colors should come from the same semantic tokens the rest of the UI uses.
---

# Tailwind CSS

Check the version in the lockfile. v4 (4.3 is current) is configured in CSS. If the project is on v3 with `tailwind.config.js`, keep v3 syntax unless the task is the upgrade. For the upgrade, use `npx @tailwindcss/upgrade` and review its diff.

## Setup (v4)

- Use the framework integration: `@tailwindcss/vite`, `@tailwindcss/postcss`, or the CLI. The stylesheet starts with `@import "tailwindcss";`. There are no `@tailwind base/components/utilities` lines.
- Sources are detected automatically, and `.gitignore`d paths are skipped. Add `@source "../path";` for class names in places detection misses, such as a package in `node_modules` or a monorepo sibling.
- A legacy JS config is loaded only through `@config "./tailwind.config.js";`. Do not create one for a new setting.
- Plugins load with `@plugin "package-name";`.

## Tokens

1. Put design tokens in `@theme { --color-brand-500: oklch(...); --font-display: ...; }`. Each variable creates utilities (`bg-brand-500`, `font-display`) and a CSS variable.
2. Use `:root` for variables that should not create utilities.
3. Override a default by redefining its variable. Remove a whole namespace with `--color-*: initial;` only when the design system replaces it entirely.
4. Prefer a token to an arbitrary value. Use an arbitrary value (`w-[37rem]`, `bg-(--my-var)`) only for a one-off that is not part of the design system.

## Class names

1. Write every class name as a complete string in source. The scanner reads files as text. `bg-${color}-500` is never generated. Map values to whole class names instead: `{ red: "bg-red-500", blue: "bg-blue-500" }`.
2. Express state with variants rather than new CSS: `hover:`, `focus-visible:`, `disabled:`, `aria-invalid:`, `data-[state=open]:`, `group-hover:`, `peer-checked:`, `has-[input:checked]:`, `motion-reduce:`, and container queries with `@container` and `@md:`.
3. Dark mode follows `prefers-color-scheme` by default. For a class or attribute toggle, declare `@custom-variant dark (&:where(.dark, .dark *));` once.
4. In v4, `hover:` applies only on devices that can hover, the important modifier comes last (`p-4!`), and a configured prefix comes first (`tw:flex`).
5. Keep class order consistent with `prettier-plugin-tailwindcss` if the repo uses it.

## Components

- Reuse through components or partials, not through `@apply` on new class names. Use `@apply` inside CSS only for third-party markup you cannot add classes to.
- Define a reusable custom utility with `@utility name { ... }`, which works with variants, instead of a plain class in a layer.
- When a component accepts `className` from callers, merge with the project's helper (for example `tailwind-merge` or `cva`) so the caller's `p-2` replaces the default `p-4` instead of both applying.

## Accessibility

Keep a visible focus style (`focus-visible:outline-2 ...`) whenever you remove the default outline. Meet contrast with the token pair, not by eye. Respect `motion-reduce:` for animations.

## Done when

The build emits every class the change uses, checked in the browser or the built CSS. No class is assembled from fragments. New colors and spacing come from `@theme` tokens. Focus is visible on each interactive element.
