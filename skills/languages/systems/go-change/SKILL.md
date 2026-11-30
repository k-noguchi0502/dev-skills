---
name: go-change
description: >-
  Change Go by checking errors where the caller can act and formatting with
  gofmt. Use when editing Go packages, modules, or go.mod.
license: MIT
metadata:
  practices: [Go change]
  reason: >-
    Go is a common language for services and tools. Its visible rule is that
    errors are values and formatting is not a matter of taste.
  reason_ja: >-
    Go はサービスとツールで広く使われる。見える規則は、エラーは値であり、整形は好みではないこと。
  relates_to:
    - name: error-handling
      because: An ignored error return is the Go form of dropping a failure.
    - name: test-design
      because: Table tests are the usual way to pin the inputs that matter.
---

# Go change

## Steps

1. Run gofmt on the files you touch. Do not hand-align unrelated blocks.
2. If the file takes `context.Context`, pass it as the first parameter through the calls you add. Do not store a request context in a struct.
3. Check an error where the caller can add context, return it, or stop. Do not assign it to `_` unless the API documents that the error is irrelevant and you say why.
4. Wrap with `fmt.Errorf("doing x: %w", err)` when you cross a boundary you own. Keep the sentinel or type a caller already switches on.
5. Add a table test for a new decision. Use the repo's module layout. Do not introduce a second test framework.

## Done when

`gofmt` is clean, new error returns are handled, and `go test` covers the new decision.
