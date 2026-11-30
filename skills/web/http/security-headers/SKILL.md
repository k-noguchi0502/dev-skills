---
name: security-headers
description: >-
  Send browser security headers: Content-Security-Policy, Strict-Transport-Security,
  X-Content-Type-Options, frame protection, and Referrer-Policy. Use when setting
  up a web server, reverse proxy, or framework middleware, or after a security
  scan reports missing headers.
license: MIT
metadata:
  practices: [Content Security Policy, HSTS, OWASP Secure Headers]
  reason: >-
    Browsers ship strong protections that are off until a header turns them on.
    The headers are the same for every stack and cost little to add.
  reason_ja: >-
    ブラウザには強力な保護があるが、ヘッダで有効にするまでは働かない。ヘッダはどの基盤でも同じで、追加の負担は小さい。
  relates_to:
    - name: xss-prevention
      because: CSP is the second layer when output encoding fails.
    - name: cors-config
      because: CORS is another header policy and must not undo these.
---

# Security headers

## Baseline

- `Strict-Transport-Security: max-age=31536000; includeSubDomains` on HTTPS sites (add `preload` only when every subdomain is ready).
- `Content-Security-Policy`: start with `default-src 'self'`, add the sources the app actually uses, avoid `'unsafe-inline'` for scripts, prefer nonces or hashes. Include `frame-ancestors`.
- `X-Content-Type-Options: nosniff`.
- `Referrer-Policy: strict-origin-when-cross-origin`.
- `Permissions-Policy` disabling features the site does not use.
- Frame protection via CSP `frame-ancestors` (and `X-Frame-Options: DENY` for older browsers) unless the page is meant to be embedded.

## Steps

1. Set headers in one place: the framework middleware or the reverse proxy the project uses.
2. Roll out CSP with `Content-Security-Policy-Report-Only` first if the app has unknown inline scripts, then enforce.
3. Verify with the browser's network panel or a header scanner.

## Done when

The baseline headers are present on HTML responses, and CSP is enforced or has a dated plan to move from report-only to enforced.
