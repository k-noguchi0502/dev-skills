---
name: client-state
description: >-
  Decide where frontend state lives (server cache, URL, component, or global
  store) and keep one source of truth for each value. Use when adding state to
  a web app, introducing a store, or fixing stale or duplicated UI data.
license: MIT
metadata:
  practices: [single source of truth, server-state caching]
  reason: >-
    Most frontend bugs about stale or inconsistent data come from copying the
    same value into several places. Choosing the owner first prevents them in any framework.
  reason_ja: >-
    古いデータや食い違いに関するフロントエンドのバグの多くは、同じ値を複数の場所へ写すことから来る。持ち主を先に決めれば、フレームワークを問わず防げる。
  relates_to:
    - name: frontend-ui
      because: State choices shape how components render and re-render.
    - name: typescript-change
      because: Typed state makes invalid combinations unrepresentable.
---

# Client state

## Choose the owner

- Data from the server: a server-state cache (the project's data-fetching library). Do not copy it into a global store.
- Shareable view state (filters, tabs, page): the URL.
- Local UI state (open, hover, input draft): the component.
- Truly global client state (theme, signed-in user): the project's existing store or context.

## Steps

1. Name the owner of each new value using the list above.
2. Derive values instead of storing them. Compute totals and filtered lists from the source.
3. Model loading, error, and empty states explicitly.
4. After a write, invalidate or update the server cache instead of patching copies in several places.
5. Do not add a new state library when the project already has one.

## Done when

Each value has one owner, derived values are computed, and the UI updates correctly after a write without a reload.
