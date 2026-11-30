---
name: react-components
description: >-
  Write and change React 19 components the way current React expects: pure
  render, state kept minimal, Effects only for synchronizing with outside
  systems, Actions for mutations, and Server Component boundaries kept explicit.
  Use when editing .jsx or .tsx React components or hooks, or when the user
  mentions React, hooks, useEffect, Server Components, Server Actions, or the
  React Compiler.
license: MIT
metadata:
  practices: [React 19.3, Rules of React, eslint-plugin-react-hooks]
  reason: >-
    React 19 changed the defaults that agents learned from older code: ref is a
    prop, Context renders without .Provider, forms submit through Actions, and
    the React Compiler memoizes for you. Most React bugs are still the same
    few: impure render, derived state copied into state, and Effects used as event handlers.
  reason_ja: >-
    React 19 では、エージェントが古いコードから覚えた既定が変わった。ref は通常の props、Context は .Provider なしで描画し、フォームは Action で送信し、メモ化は React Compiler が行う。それでも React のバグの多くは同じ少数の型に収まる。描画が純粋でない、派生できる値を state に複製する、Effect をイベントハンドラ代わりに使う。
  relates_to:
    - name: shadcn
      because: A new component in this organization's React apps is added through the shadcn CLI before it is written by hand.
    - name: frontend-ui
      because: Loading, empty, and error states of a component follow the general interface skill.
    - name: client-state
      because: Where state lives, server cache versus local state, is decided there.
    - name: typescript-change
      because: TSX props and hook signatures follow the TypeScript change rules.
    - name: next-dev-loop
      because: A Next.js UI change is verified in the running dev server with the framework's own loop.
    - name: svelte-core-bestpractices
      because: A Svelte component follows the Svelte team's practices instead of React's.
    - name: xss-prevention
      because: dangerouslySetInnerHTML and URL props are the React paths around escaping.
---

# React components

Check the React version in the lockfile first. This skill targets React 19 (19.3 is current). On React 18 or older, keep the patterns already in the codebase.

## Render

1. Render is a pure function of props, state, and context. Do not mutate props, write to refs, or start requests during render.
2. Follow the Rules of Hooks: call hooks at the top level of a component or custom hook, never conditionally. Keep `eslint-plugin-react-hooks` at its latest version and fix its findings. Its React Compiler rules flag code the compiler cannot optimize.
3. Use stable keys from the data, not array indexes, for lists that reorder, insert, or delete.
4. Compose with `children` and small components before adding configuration props. Do not copy props into state.

## State and Effects

1. Keep state minimal. Compute values derivable from props or other state during render. Do not sync them with an Effect.
2. To reset a subtree when an identity changes, give it a `key`. Do not reset it from an Effect.
3. Use an Effect only to synchronize with something outside React, such as a subscription, a socket, or a non-React widget, and return the cleanup. Handle a user action in its event handler, not in an Effect that watches state.
4. When an Effect needs the latest value of something without re-running, read it through `useEffectEvent`. Do not remove the dependency or silence the linter.
5. Fetch data with the framework's loader, a Server Component, or the project's data library. Do not write a hand-made `useEffect` fetch when one of those exists. If you must write one, handle races and cancellation.

## Memoization

If the React Compiler is enabled (a babel or SWC plugin, or framework config), do not add `useMemo`, `useCallback`, or `memo` by hand. Write plain code. Without the compiler, memoize only a measured slow path or a value whose identity a dependency array or a memoized child needs.

## React 19 APIs

- `ref` is a regular prop on function components. New code does not need `forwardRef`.
- Render `<Context value={...}>` directly. `<Context.Provider>` is the legacy form.
- Forms: pass an async function to `<form action>`. Use `useActionState` for the result and pending state, `useFormStatus` in a child for the submit button, and `useOptimistic` for an immediate UI update that rolls back on failure. Call a dispatch function outside a form inside `startTransition`.
- `use(promise)` reads a promise passed from the server or a cache inside Suspense. Do not create the promise during the same render.
- `<Activity mode="hidden">` keeps hidden UI's state and unmounts its Effects. Use it instead of unmounting when the user is likely to return.
- 19.3: `<ViewTransition>` animates updates made in a Transition. `ref` on a `<Fragment>` gives DOM access to its children. `use(browser())` from `react-dom` renders a component only on the client, behind a Suspense fallback.

## Server Components and Server Functions

1. Components are Server Components by default in RSC frameworks. Add `'use client'` only at the boundary that needs state, Effects, or browser APIs, and keep the boundary low in the tree.
2. Props that cross into a client component are serialized. Pass plain data, not class instances or secrets.
3. Every function marked `'use server'` is a public HTTP endpoint. Inside it, validate input, check the session, and authorize the action, even when the UI only shows the button to some users.

## Accessibility and safety

- Use native elements (`button`, `a`, `label`, `input`) before ARIA on a `div`. For complex widgets (combobox, menu, grid, date picker), use an accessible primitive library such as React Aria instead of hand-rolling keyboard handling.
- Avoid `dangerouslySetInnerHTML`. If it is unavoidable, pass only HTML sanitized at that point. With Trusted Types enforced, pass a `TrustedHTML` value; React 19.3 forwards it without converting it to a string.
- Do not render a user-supplied URL into `href` or `src` without allowing only http(s).

## Done when

- The linter, the typecheck, and the component tests pass. Tests use React Testing Library queries by role and name.
- No new Effect derives state or handles a user event.
- Each new `'use server'` function checks input and authorization.
