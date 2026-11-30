---
name: web-performance
description: >-
  Improve page load and interaction speed against Core Web Vitals (LCP, INP,
  CLS) with measured changes to assets, rendering, and data fetching. Use when
  a page is slow, a bundle grew, or the user mentions Lighthouse, Core Web
  Vitals, or page speed.
license: MIT
metadata:
  practices: [Core Web Vitals, performance budgets]
  reason: >-
    Many users browse on slow phones and networks. Core Web Vitals are the
    shared, field-measured definition of a fast page.
  reason_ja: >-
    多くの利用者は遅い端末と回線で閲覧する。Core Web Vitals は、実測に基づく「速いページ」の共通定義。
  relates_to:
    - name: performance-change
      because: The same measure-first discipline applies in the browser.
    - name: http-caching
      because: Cache headers decide whether returning visitors download assets again.
    - name: frontend-ui
      because: Layout shifts usually come from components without reserved space.
    - name: images-and-icons
      because: Unsized images are the usual source of layout shift and a slow LCP.
---

# Web performance

## Steps

1. Measure first: field data if available, otherwise Lighthouse or the browser's performance panel on a throttled mobile profile. Record LCP, INP, and CLS.
2. LCP: make the main image or text discoverable early, size and compress images, use modern formats, and avoid render-blocking scripts and fonts.
3. INP: break up long tasks, defer non-critical JavaScript, and avoid heavy work in input handlers.
4. CLS: reserve space for images, embeds, and ads with width and height or aspect ratio. Do not insert content above existing content.
5. Bundle: code-split routes, remove unused dependencies, and check the bundle analyzer after adding a package.
6. Data: avoid request waterfalls. Fetch in parallel or on the server.
7. Measure again the same way and keep only changes that moved the metric.

## Done when

Before and after metrics are recorded, and the change improves the target metric without regressing the others.
