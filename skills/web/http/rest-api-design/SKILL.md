---
name: rest-api-design
description: >-
  Design HTTP resource endpoints with consistent paths, methods, status codes,
  pagination, and error bodies. Use when adding a new REST endpoint or
  resource, or reviewing an API design.
license: MIT
metadata:
  practices: [HTTP semantics (RFC 9110), Problem Details (RFC 9457)]
  reason: >-
    HTTP already defines what methods and status codes mean, and clients,
    proxies, and caches act on those meanings. Following them makes an API predictable to everyone.
  reason_ja: >-
    HTTP はメソッドとステータスコードの意味を既に定めていて、クライアント、プロキシ、キャッシュはその意味で動く。それに従うと API は誰にとっても予測可能になる。
  relates_to:
    - name: api-contract
      because: Once published, the design becomes a contract that evolves compatibly.
    - name: http-caching
      because: Safe methods and validators make responses cacheable.
    - name: rate-limiting
      because: 429 and Retry-After are part of the HTTP surface.
    - name: api-documentation
      because: The design is only usable once it is documented.
---

# REST API design

## Rules

- Paths name resources with plural nouns: `/orders/{id}/items`. Actions that are not CRUD get a sub-resource or a clear verb path, consistently.
- Methods: GET reads and is safe, PUT replaces and is idempotent, PATCH partially updates, POST creates or triggers, DELETE removes.
- Status codes: 200/201/204 for success, 400 for malformed input, 401 unauthenticated, 403 forbidden, 404 not found, 409 conflict, 422 validation failure if the project uses it, 429 too many requests, 5xx only for server faults.
- Errors: one shape for every endpoint, such as Problem Details, with a stable machine code.
- Pagination: cursor-based for large or changing collections, with a limit and a next link or cursor.
- POST endpoints that clients retry accept an `Idempotency-Key`.
- Timestamps in ISO 8601 UTC. IDs as strings.

## Steps

1. Follow the existing API's conventions where they differ from these rules. Consistency within an API wins.
2. Write the request and response examples, including one error, before implementing.

## Done when

The endpoint's methods and status codes match HTTP meanings and the rest of the API, and errors use the shared shape.
