---
name: csrf-protection
description: >-
  Protect state-changing requests that rely on cookies from cross-site request
  forgery with SameSite cookies, tokens, and origin checks. Use when adding a
  form, a POST/PUT/PATCH/DELETE endpoint used by a browser, or changing cookie
  settings.
license: MIT
metadata:
  practices: [synchronizer token, SameSite cookies, origin verification]
  reason: >-
    Browsers attach cookies to cross-site requests unless told otherwise, so
    any cookie-authenticated write needs proof that the request came from the app itself.
  reason_ja: >-
    ブラウザは指示がない限りクロスサイトのリクエストにもクッキーを付ける。クッキー認証の書き込みには、アプリ自身からのリクエストである証拠が要る。
  relates_to:
    - name: session-management
      because: The session cookie's SameSite and Secure flags are the first layer.
    - name: cors-config
      because: CORS is not CSRF protection, and a loose CORS policy can undo it.
---

# CSRF protection

## Decide

- Token-in-header APIs (bearer tokens not stored in cookies) are not exposed to CSRF in the same way. Cookie-authenticated endpoints are.

## Steps

1. Never change state on GET or HEAD.
2. Set session cookies with `SameSite=Lax` or `Strict`, plus `Secure` and `HttpOnly`.
3. Use the framework's CSRF middleware for forms and cookie-authenticated XHR. Do not disable it for one route to make a request work.
4. For APIs, also verify the `Origin` (or `Sec-Fetch-Site`) header against an allowlist on writes.
5. Do not exempt an endpoint because it is called by your own frontend. That is the case CSRF abuses.
6. Test that a write without a valid token or with a foreign origin is rejected.

## Done when

Every cookie-authenticated write requires a token or a verified same origin, and a forged request fails in a test.
