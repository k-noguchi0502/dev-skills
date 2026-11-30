---
name: api-contract
description: >-
  Change an HTTP or RPC contract so existing clients keep working, or mark the
  break explicitly. Use when adding or changing an endpoint, request, response,
  status code, or public event.
license: MIT
metadata:
  practices: [compatible API evolution]
  reason: >-
    Clients ship on a different schedule from servers. Additive response
    fields and stable error codes are the compatibility rules those clients rely on.
  reason_ja: >-
    クライアントはサーバと別の日程で出荷される。レスポンスへの追加と、安定したエラーコードが、クライアントが頼る互換の規則。
  relates_to:
    - name: error-handling
      because: Callers branch on the error contract, so a new failure needs a stable code and a caller-visible meaning.
    - name: release-versioning
      because: Removing or redefining a field is a major change and belongs in the release notes.
    - name: internationalization
      because: User-facing strings in a payload are content, not a stable machine contract.
    - name: cryptography-use
      because: A public identifier is a random value from a vetted generator, not a guessable sequence.
---

# API contract

## Compatible change

- Add an optional request field with a default the old client already produces by omission.
- Add a response field old clients can ignore.
- Add an endpoint. Do not reuse a path for a new meaning.

## Break

These are breaks: removing a field, changing a type, changing the meaning of a status or error code, or requiring a new request field. Ship them under a new version or a new path, and name the old one the caller must leave.

## Steps

1. Write one example of the request and the response before and after.
2. Say which clients are in production and whether they tolerate the addition.
3. Document the error cases a caller can hit, with the code and the condition, not only the happy path.
4. Keep identifiers and timestamps in the form the API already uses.
5. A public identifier is unguessable. Do not put a database sequence, or any other internal key, in a URL, a token, or a response.

## Done when

An old client either still works, or the break and the migration are explicit.
