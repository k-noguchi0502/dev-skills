---
name: rate-limiting
description: >-
  Limit request rates per user, key, and source to protect availability and
  stop guessing, with 429 responses and Retry-After. Use when exposing a public
  endpoint, login or OTP routes, expensive operations, or an API with quotas.
license: MIT
metadata:
  practices: [token bucket, HTTP 429 with Retry-After]
  reason: >-
    Public endpoints receive automated traffic from day one. Limits are what
    keep one client from taking the service down or brute-forcing a login.
  reason_ja: >-
    公開エンドポイントには初日から自動化されたトラフィックが来る。制限が、一つのクライアントによるサービス停止やログインの総当たりを防ぐ。
  relates_to:
    - name: authentication
      because: Sign-in and recovery endpoints need tight limits per account.
    - name: rest-api-design
      because: 429 and Retry-After are part of the API's contract.
---

# Rate limiting

## Steps

1. Choose the key: authenticated user or API key first, source IP as a fallback. Login and OTP routes also limit per target account.
2. Choose the algorithm the platform supports (token bucket or sliding window) and store counters in a shared store when there are several instances.
3. Set limits from real usage plus headroom. Expensive operations get their own lower limit.
4. Respond with 429 and `Retry-After`. Optionally expose remaining quota headers.
5. Do not trust client-supplied forwarding headers for the IP unless they come from your own proxy.
6. Log and monitor limit hits so legitimate clients hitting limits are visible.

## Done when

Exceeding the limit returns 429 with Retry-After, the limit holds across instances, and sensitive routes are limited per account.
