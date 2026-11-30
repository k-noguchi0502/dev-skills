---
name: cache-strategy
description: >-
  Add an application cache with a defined key, lifetime, invalidation rule, and
  stampede protection. Use when adding Redis, Memcached, or in-memory caching,
  or debugging stale cached data.
license: MIT
metadata:
  practices: [cache-aside, TTL and explicit invalidation]
  reason: >-
    Caches make systems fast and wrong at the same time if invalidation is an
    afterthought. Naming the key, owner, and expiry up front is the portable fix.
  reason_ja: >-
    無効化を後回しにしたキャッシュは、システムを速くすると同時に間違ったものにする。キー、持ち主、期限を先に決めるのが、どこでも通用する対策。
  relates_to:
    - name: http-caching
      because: HTTP and application caches must agree on freshness.
    - name: performance-change
      because: Add a cache only when a measurement shows the need.
    - name: access-control
      because: A cache key that omits the user or tenant leaks data across them.
---

# Cache strategy

## Steps

1. Justify it with a measurement. Name the slow operation the cache saves.
2. Define the key: include every input that changes the result, including user or tenant when data is private, and a version prefix.
3. Define freshness: a TTL, and explicit invalidation on writes that change the source.
4. Use cache-aside by default: read cache, on miss load and store. Do not cache errors unless deliberately and briefly.
5. Prevent stampedes on hot keys: request coalescing, a lock, or early refresh with jitter.
6. Treat the cache as optional: the system works, more slowly, when the cache is down.
7. Do not cache secrets or tokens unless the store is protected like the source.

## Done when

The key, TTL, and invalidation are written down, private data is keyed per owner, and the app works with the cache unavailable.
