---
name: react-aria-components
description: >-
  Build accessible custom UI with React Aria Components or React Aria hooks:
  pick the right component, compose its required parts, style its states
  through data attributes or render props, and wire routing, forms, and locale.
  Use when code imports react-aria-components or react-aria, or the user wants
  an accessible select, combobox, menu, dialog, table, date picker, or other
  widget in React without a styled design system.
license: MIT
metadata:
  practices: [React Aria Components 1.x, WAI-ARIA Authoring Practices]
  reason: >-
    Comboboxes, menus, grids, and date pickers are where hand-written React
    most often fails keyboard and screen-reader users. React Aria from Adobe
    implements those WAI-ARIA patterns across mouse, touch, keyboard, and
    assistive tech, and leaves all styling to you.
  reason_ja: >-
    コンボボックス、メニュー、グリッド、日付ピッカーは、手書きの React がキーボードとスクリーンリーダーの利用者を最も取りこぼす部品。Adobe の React Aria はこれらの WAI-ARIA パターンをマウス、タッチ、キーボード、支援技術のすべてで実装し、見た目は利用者に任せる。
  relates_to:
    - name: accessibility
      because: React Aria supplies the behavior; names, contrast, and focus visibility are still checked there.
    - name: react-components
      because: Components built on React Aria are React components and follow its rules.
    - name: tailwind-css
      because: Tailwind is the common way to style React Aria's state data attributes.
    - name: internationalization
      because: React Aria localizes dates, numbers, and right-to-left layout through I18nProvider.
---

# React Aria Components

Each page of the docs is available as Markdown: append `.md` to a `https://react-aria.adobe.com/` page URL, for example `https://react-aria.adobe.com/ComboBox.md`. Read the page for the component before using it; the anatomy differs by component. Adobe also publishes an official skill and an MCP server (see `https://react-aria.adobe.com/ai`).

## Choose

1. Prefer a React Aria component over a custom widget whenever an ARIA pattern exists: `Select`, `ComboBox`, `Autocomplete`, `Menu`, `Dialog` and `Modal`, `Popover`, `Tabs`, `Table`, `GridList`, `Tree`, `DatePicker`, `Slider`, `Toast`, and others.
2. Use the components package (`react-aria-components`) by default. Drop to the hooks (`react-aria`) only when you need a DOM structure the components cannot produce.
3. Check whether the project already has a wrapper layer, for example from the React Aria starter kits. Extend those wrappers instead of styling raw components in each feature.

## Compose

1. Render the parts the docs list for the component. For example, a `Select` needs `Label`, `Button` containing `SelectValue`, and `Popover` containing `ListBox`. Missing parts break labeling or keyboard support, often with no warning.
2. Every field needs an accessible name: a `Label` child, or `aria-label` when there is no visible label.
3. Collections: pass static children, or pass `items` with a render function. Give each item a stable `id` and selection keys from your data. For long lists, wrap the collection in `Virtualizer`.
4. Use `onPress`, not `onClick`, on React Aria buttons. It normalizes mouse, touch, and keyboard input.
5. Use `isDisabled`, `isRequired`, `isInvalid`, and `isOpen` with `onOpenChange` instead of setting the matching DOM or ARIA attributes yourself.

## Style

- Components render default class names (`react-aria-ComboBox`) and expose state as data attributes: `[data-selected]`, `[data-focus-visible]`, `[data-pressed]`, `[data-disabled]`, `[data-invalid]`.
- With Tailwind, either use `data-[selected]:` variants or install `tailwindcss-react-aria-components` (v2 for Tailwind 4, added with `@plugin`) to write `selected:`, `focus-visible:`, `pressed:`.
- `className`, `style`, and `children` accept functions of the render state, for example `({isSelected}) => ...`.
- Size a popover with the CSS variables React Aria sets, for example `w-(--trigger-width)`.
- Always style `focus-visible`. Hover styles in React Aria do not apply on touch, which is intended.

## Integrate

- Routing: render `RouterProvider` once at the root with the router's `navigate` (and `useHref` if the app has a base path). After that, components with `href` (`Link`, `MenuItem`, `Tab`, rows) navigate client-side.
- Forms: wrap fields in `Form`. Use native constraint props (`isRequired`, `minLength`, `type`) and `validate` for custom rules. Pass server errors through `Form`'s `validationErrors`, keyed by field `name`. Choose `validationBehavior` deliberately: native blocks submission, while `"aria"` only marks the field invalid.
- Locale: wrap the app in `I18nProvider` with the user's locale. Use `@internationalized/date` values for date components, not `Date` objects.
- Overlays: let `Modal` and `Popover` manage focus, dismissal, and scroll lock. Do not add your own focus trap.

## Test

Query by role and name with Testing Library. For complex patterns use `@react-aria/test-utils`: `new User({interactionType})`, then `createTester('Select' | 'Table' | 'Menu' | ...)`. Test keyboard interaction as well as mouse.

## Done when

The widget works with only a keyboard, a screen reader announces its name and state, focus-visible styling is present, and the tests cover at least one keyboard path.
