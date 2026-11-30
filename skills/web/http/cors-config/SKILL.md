---
name: cors-config
description: >-
  Configure Cross-Origin Resource Sharing with an explicit origin allowlist and
  without reflecting arbitrary origins with credentials. Use when a browser
  reports a CORS error, a frontend calls an API on another origin, or CORS
  middleware is added.
license: MIT
metadata:
  practices: [CORS, same-origin policy]
  reason: >-
    CORS errors are among the most common web integration problems, and the
    quick fix of allowing every origin with credentials removes the browser's protection.
  reason_ja: >-
    CORS エラーは最も多い WEB 連携の問題の一つ。すべてのオリジンを資格情報付きで許可する応急処置は、ブラウザの保護を外してしまう。
  relates_to:
    - name: csrf-protection
      because: CORS does not stop forms or simple requests. CSRF defenses still apply.
    - name: security-headers
      because: Both are response headers that define what the browser allows.
---

# CORS configuration

## Steps

1. Ask whether CORS is needed. Serving the frontend and API from the same origin, or proxying, avoids it.
2. Allow an explicit list of origins from configuration. Match exactly, including scheme and port.
3. Never combine `Access-Control-Allow-Credentials: true` with `*` or with reflecting the request's `Origin` unchecked.
4. Allow only the methods and headers the frontend uses. Set `Access-Control-Max-Age` for preflight caching.
5. Expose only response headers the client needs via `Access-Control-Expose-Headers`.
6. Add `Vary: Origin` when the response depends on the origin.
7. Test from an allowed and a disallowed origin.

## Done when

The intended origin works, an unlisted origin is refused by the browser, and credentials are never shared with arbitrary origins.
