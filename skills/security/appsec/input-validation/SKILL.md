---
name: input-validation
description: >-
  Validate untrusted input at the boundary against an explicit schema: type,
  length, range, and allowed values. Use when adding a request handler, a form
  field, a CLI argument, a message consumer, or any parser of outside data.
license: MIT
metadata:
  practices: [allowlist validation, OWASP ASVS input validation]
  reason: >-
    Every attack class in the OWASP Top 10 that starts with data starts with a
    boundary that accepted more than it needed. An allowlist schema at that
    boundary is the shared first defense.
  reason_ja: >-
    OWASP Top 10 のうちデータから始まる攻撃は、必要以上を受け入れた境界から始まる。その境界での許可リスト型スキーマが共通の第一防御。
  relates_to:
    - name: injection-prevention
      because: Validation narrows input, but the sink still needs parameterization.
    - name: api-contract
      because: The validated schema is the request contract clients rely on.
    - name: form-handling
      because: Client-side checks help users. The server check is the one that counts.
---

# Input validation

## Steps

1. Find the boundary: HTTP handler, queue consumer, file parser, CLI. Validate there, once, before business logic.
2. Describe what is allowed: type, length limits, numeric range, enumerations, and format. Reject everything else. Do not try to list bad characters.
3. Use the schema library the project already has. Parse into a typed value, then pass only the parsed value inward.
4. Bound size before parsing: body size, array length, nesting depth, and file size.
5. Return a validation error the caller can act on, without echoing the raw input into HTML or logs.
6. Treat validation as narrowing, not as escaping. Output encoding and query parameters are still required at the sink.

## Done when

An input outside the schema is rejected at the boundary with a clear error, and inner code only sees parsed values.
