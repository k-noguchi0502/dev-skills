---
name: session-management
description: >-
  Create, store, rotate, and end sessions and tokens so a stolen or stale one
  has limited use. Use when changing cookies, session storage, JWT handling,
  token lifetime, sign-out, or "remember me".
license: MIT
metadata:
  practices: [secure cookies, token expiry and rotation]
  reason: >-
    After sign-in, the session token is the credential. How it is stored,
    rotated, and revoked decides how much a leak costs.
  reason_ja: >-
    サインイン後はセッショントークンが資格情報になる。保存、更新、失効の方法が、漏れたときの被害を決める。
  relates_to:
    - name: csrf-protection
      because: Cookie sessions need CSRF defenses on writes.
    - name: authentication
      because: Sessions start at sign-in and must rotate there.
---

# Session management

## Steps

1. Browser sessions: cookie with `Secure`, `HttpOnly`, `SameSite=Lax` or stricter, and a narrow `Path` and `Domain`. Do not store session tokens in `localStorage`.
2. Generate identifiers with a cryptographic random source and enough length. Use the framework's generator.
3. Rotate the identifier on sign-in and on privilege change.
4. Expire on idle and on absolute lifetime. Refresh tokens rotate on use, and reuse of an old refresh token revokes the family.
5. Sign-out invalidates the session on the server, not only on the client.
6. JWTs: verify signature, algorithm allowlist, issuer, audience, and expiry. Keep them short-lived when they cannot be revoked.
7. Never log tokens or put them in URLs.

## Done when

A token copied after sign-out or after expiry is rejected, and cookies carry the secure flags.
