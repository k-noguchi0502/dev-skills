---
name: injection-prevention
description: >-
  Keep untrusted data out of the code path of SQL, shell commands, templates,
  LDAP, and query languages by passing it as data. Use when building a query,
  running a subprocess, rendering a server template, or evaluating an
  expression with any value that came from outside.
license: MIT
metadata:
  practices: [parameterized queries, OWASP injection prevention]
  reason: >-
    Injection is one of the oldest and most reported vulnerability classes in
    every language. The fix is the same everywhere: separate code from data at the sink.
  reason_ja: >-
    インジェクションはどの言語でも最も古く、最も多く報告される脆弱性の一つ。対策はどこでも同じで、出口でコードとデータを分ける。
  relates_to:
    - name: input-validation
      because: Validation narrows what arrives. Parameterization is what makes the sink safe.
    - name: sql-query
      because: Most injection bugs are in hand-built SQL.
    - name: shell-script
      because: Unquoted variables in shell are command injection.
---

# Injection prevention

Defensive guidance for the code in front of you. Do not write attack payloads.

## By sink

- SQL: bound parameters or the ORM's query builder. Identifiers such as column names come from a fixed allowlist in code, never from the request.
- Shell: call the program with an argument array, not through a shell string. If a shell is unavoidable, quote every expansion and pass `--` before user values.
- Templates: render user values as variables with auto-escaping on. Never build a template source from user text.
- Expressions, LDAP, XPath, NoSQL operators: use the library's escaping or parameter form. Reject operator keys such as `$where` in JSON filters.
- Dynamic code: do not pass outside data to `eval`, `exec`, `Function`, or deserializers that build arbitrary types.

## Steps

1. Trace each new outside value to every sink it reaches.
2. Replace string building at that sink with the parameter form above.
3. Add a test with a value containing quotes, separators, and operator characters, and assert it is treated as plain data.

## Done when

No sink in the diff concatenates outside data into code, and the test value round-trips as data.
