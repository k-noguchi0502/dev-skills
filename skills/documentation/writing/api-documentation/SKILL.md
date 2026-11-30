---
name: api-documentation
description: >-
  Document an API with a machine-readable spec plus examples, authentication,
  errors, and limits a client developer needs. Use when publishing or changing
  an API, writing OpenAPI or AsyncAPI specs, or API reference docs.
license: MIT
metadata:
  practices: [OpenAPI, example-driven reference]
  reason: >-
    Client developers in other teams and countries integrate from the docs
    alone. A spec plus working examples is what lets them do it without a meeting.
  reason_ja: >-
    他チームや他国のクライアント開発者は、ドキュメントだけで連携する。仕様と動く例があれば、打ち合わせなしで連携できる。
  relates_to:
    - name: api-contract
      because: The docs describe the contract and its compatibility promises.
    - name: technical-writing
      because: Guides around the reference follow task-based writing.
    - name: rest-api-design
      because: Consistent design makes the reference shorter and clearer.
---

# API documentation

## Steps

1. Keep a machine-readable spec (OpenAPI for HTTP, AsyncAPI for events) next to the code, and generate or validate it in CI.
2. For each operation: purpose, request and response schemas, a realistic example of each, and every error with its code and cause.
3. Document authentication, scopes, rate limits, pagination, and idempotency once, and link them.
4. Write a quickstart: the shortest path from credentials to one successful call, with copyable commands.
5. Mark deprecated fields and endpoints with the removal date and the replacement.
6. Keep a changelog of API changes.

## Done when

A new client developer can make a successful call and handle the documented errors from the docs alone.
