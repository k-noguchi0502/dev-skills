---
name: seo-metadata
description: >-
  Give public pages a unique title, description, canonical URL, structured
  data, and crawlable content. Use when adding a public page or route, changing
  URLs, or when the user mentions SEO, Open Graph, sitemaps, or search ranking.
license: MIT
metadata:
  practices: [semantic HTML, canonical URLs, structured data]
  reason: >-
    Search engines and link previews read the same metadata worldwide. Pages
    without it are hard to find and share, no matter how good the content is.
  reason_ja: >-
    検索エンジンとリンクプレビューは世界中で同じメタデータを読む。それがないページは、内容が良くても見つけにくく共有しにくい。
  relates_to:
    - name: frontend-ui
      because: Semantic headings and links are both UI structure and crawl structure.
    - name: internationalization
      because: Localized pages need hreflang and per-locale metadata.
    - name: web-performance
      because: Page speed is part of how search engines rank pages.
---

# SEO metadata

Apply only to pages meant to be public and indexed.

## Steps

1. A unique `<title>` and meta description per page, written for the reader.
2. One `<h1>`, a logical heading order, and descriptive link text.
3. A canonical URL. Redirect old URLs with 301 when paths change.
4. Open Graph and social card tags for shareable pages.
5. Structured data (JSON-LD, schema.org) when the page is a product, article, event, or similar type.
6. Content that is present in the server-rendered HTML or reliably rendered for crawlers.
7. Keep `robots.txt` and the sitemap in sync with what should be indexed. Mark private pages `noindex`.
8. Localized pages: `hreflang` alternates and translated metadata.

## Done when

The page has unique metadata and a canonical URL, and private pages are not indexable.
