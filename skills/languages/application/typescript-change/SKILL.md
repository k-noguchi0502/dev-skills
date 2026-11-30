---
name: typescript-change
description: >-
  Change TypeScript without widening public types to any, and match the
  module style already in the file. Use when editing TypeScript or TSX source,
  types, or the project's tsconfig.
license: MIT
metadata:
  practices: [TypeScript change]
  reason: >-
    TypeScript is the shared type layer for web clients and for a large share
    of Node services. Public any erases the check those codebases added the language for.
  reason_ja: >-
    TypeScript はウェブクライアントと、Node サービスの大きな部分の共通の型層。公開 API の any は、そのために言語を入れた検査を消す。
  relates_to:
    - name: test-design
      because: A type that compiles can still encode the wrong behavior. Test the behavior.
    - name: frontend-ui
      because: A TSX change that renders UI also follows the interface skills.
    - name: typescript-strict
      because: Turning on strict, or fixing strict errors, is its own task with the TypeScript team's rules.
---

# TypeScript change

## Steps

1. Match the file's module style, null handling, and component pattern. Do not drive a new compiler setting through one change.
2. Do not add `any` or a blanket `ts-ignore` on a signature you export. Narrow with a type guard or an explicit union.
3. Handle a rejected promise at the boundary that can act. Do not leave a floating rejection.
4. Keep server and client types honest: do not trust a response by casting it to the wished type. Validate at the boundary if the repo already has a validator. If it does not, check the fields you branch on.
5. Run the repo's typecheck and the test command that covers the file.

## Done when

The typecheck is clean without a new suppression, and the behavior a caller sees is tested.
