---
name: secure-change
description: >-
  Review a change for authorization, untrusted input, and secrets before it
  merges. Use when the diff touches auth, queries, file paths, uploads,
  redirects, deserialization, or configuration secrets.
license: MIT
metadata:
  practices: [defensive secure change]
  reason: >-
    The same few mistakes show up in every web and service stack: missing
    authorization, trusting client input, and writing secrets into logs or repos.
  reason_ja: >-
    同じ少数のミスが、どのウェブもサービスでも出る。認可漏れ、クライアント入力の信用、秘密のログやリポジトリへの書き込み。
  relates_to:
    - name: code-review
      because: This checklist is part of review when the diff crosses a trust boundary.
    - name: dependency-update
      because: A dependency bump is a supply-chain change and needs the same "what entered the build" question.
    - name: access-control
      because: The authorization check expands into object-level rules there.
    - name: injection-prevention
      because: The input check expands into per-sink rules there.
    - name: threat-modeling
      because: A new trust boundary is cheaper to model before review than after.
---

# Secure change

Work defensively on the change in front of you. Do not turn this into exploit research, payloads, or steps for breaking a control.

## Checks

1. Authorization: every new read or write of private state checks the caller's right to that object, not only that the caller is signed in.
2. Input: query values, paths, and commands are passed as data. Build queries with parameters. Resolve paths inside an expected root. Do not pass client text to a shell or a template engine that executes it.
3. Output: encode content for the context that renders it. A redirect target stays on an allowlist the server owns.
4. Secrets: no credential, token, or private key in source, fixtures, or logs. Configuration comes from the environment or the project's secret store.
5. Deserialization: do not load object graphs from untrusted bytes with a loader that constructs arbitrary types.
6. Tests: prove the denied caller is rejected. Do not weaken a check to make a test pass.

## Done when

Each new trust boundary has an allow decision, an input that cannot change that decision by its shape, and no secret in the diff.
