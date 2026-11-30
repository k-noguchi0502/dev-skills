---
name: ssrf-prevention
description: >-
  Stop server-side request forgery when the server fetches a URL supplied or
  influenced by a user. Use when adding URL previews, webhooks, image fetching,
  imports from a URL, or any outbound HTTP request whose target comes from input.
license: MIT
metadata:
  practices: [egress allowlisting, OWASP SSRF prevention]
  reason: >-
    A server can reach internal networks and cloud metadata endpoints that the
    user cannot. Letting input choose the target turns the server into the user's proxy.
  reason_ja: >-
    サーバは利用者が届かない内部ネットワークやクラウドのメタデータに届く。入力に接続先を選ばせると、サーバが利用者の代理になる。
  relates_to:
    - name: webhook-integration
      because: Outbound webhooks are user-chosen URLs by design.
    - name: input-validation
      because: Scheme and host parsing is part of validating the URL.
---

# SSRF prevention

## Steps

1. Prefer an allowlist of hosts the feature needs. Use a denylist only when the feature must reach arbitrary public hosts.
2. Allow only `https` (and `http` if required). Reject other schemes such as `file:`, `gopher:`, and `ftp:`.
3. Resolve the hostname and reject private, loopback, link-local, and metadata address ranges for IPv4 and IPv6. Connect to the address you checked, so a second DNS answer cannot change it.
4. Disable redirects or re-check every redirect target with the same rules.
5. Set short timeouts and a response size limit. Do not return raw internal error text to the user.
6. Where possible, send these requests through an egress proxy that enforces the same policy.

## Done when

A URL pointing to a private or metadata address is refused, including through a redirect, and a test proves it.
