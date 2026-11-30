---
name: http-caching
description: >-
  Set Cache-Control, ETag, and Vary so browsers and CDNs cache public responses
  and never cache private ones. Use when serving static assets, adding a CDN,
  making an API response cacheable, or debugging stale content.
license: MIT
metadata:
  practices: [HTTP caching (RFC 9111), content-hashed assets]
  reason: >-
    Every browser and CDN follows the same caching headers. Correct headers make
    pages fast; a wrong one serves one user's data to another.
  reason_ja: >-
    どのブラウザも CDN も同じキャッシュヘッダに従う。正しいヘッダはページを速くし、誤ったヘッダはある利用者のデータを別の利用者に返す。
  relates_to:
    - name: web-performance
      because: Repeat visits are fast only when assets are cached.
    - name: cache-strategy
      because: Application caches and HTTP caches must agree on freshness.
    - name: rest-api-design
      because: Only safe methods with validators can be cached and revalidated.
---

# HTTP caching

## Rules

- Static assets with a content hash in the filename: `Cache-Control: public, max-age=31536000, immutable`.
- HTML entry points: `no-cache` (revalidate each time) with an `ETag` or `Last-Modified`.
- Personalized or authenticated responses: `private` or `no-store`. Never `public` on a response that depends on the cookie or Authorization header.
- Responses that vary by header (language, encoding): set `Vary` to that header.
- API GET responses: add an `ETag` and honor `If-None-Match` with 304 when the data allows it.

## Steps

1. Classify each response the change touches: immutable asset, public dynamic, or private.
2. Set the header from the rules above at the server or CDN config the project already uses.
3. Check with a request twice (browser network panel or curl): the second response should be a cache hit or a 304, and private responses must not be stored by the CDN.

## Done when

Public assets are cached long, HTML revalidates, and no private response can be served from a shared cache.
