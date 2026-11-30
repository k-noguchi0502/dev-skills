---
name: xss-prevention
description: >-
  Prevent cross-site scripting by encoding output for its context and keeping
  untrusted HTML out of the DOM. Use when rendering user content, using
  innerHTML or dangerouslySetInnerHTML, building URLs from input, or adding
  rich-text or Markdown rendering.
license: MIT
metadata:
  practices: [contextual output encoding, Content Security Policy]
  reason: >-
    Cross-site scripting lets one user's content run as another user's session
    in the browser. Context-aware encoding plus a restrictive policy is the
    standard defense across frameworks.
  reason_ja: >-
    クロスサイトスクリプティングは、ある利用者の内容を別の利用者のセッションとしてブラウザで実行させる。文脈に応じたエンコードと制限的なポリシーが、フレームワークを問わない標準の防御。
  relates_to:
    - name: security-headers
      because: Content-Security-Policy limits the damage when an encoding is missed.
    - name: frontend-ui
      because: Components are where raw HTML insertion sneaks in.
    - name: input-validation
      because: Validation reduces the surface, but encoding at output is still required.
---

# XSS prevention

## Steps

1. Let the framework escape. Render user values as text bindings, not as HTML.
2. Find every raw-HTML insertion in the diff: `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`, `|safe`, unescaped template tags. Remove it or sanitize with a maintained HTML sanitizer configured to an allowlist.
3. URLs from input: allow only `https:` and `http:` (or relative paths) before putting them in `href` or `src`. Reject `javascript:` and `data:` for navigation.
4. Attributes and scripts: never place user data inside an inline `<script>` or event-handler attribute. Pass data through a JSON data attribute or an API call.
5. Markdown and rich text: render with raw HTML disabled, or sanitize the output.
6. Keep a Content-Security-Policy that blocks inline script where the project can support it.

## Done when

User content containing markup renders as visible text or as sanitized allowlisted markup, and no new raw-HTML sink takes unsanitized data.
