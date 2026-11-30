---
name: oauth-oidc
description: >-
  Integrate OAuth 2.0 and OpenID Connect sign-in or API delegation with the
  authorization code flow, PKCE, and full token validation. Use when adding
  "Sign in with ...", calling a third-party API on a user's behalf, or
  validating ID or access tokens.
license: MIT
metadata:
  practices: [OAuth 2.0 authorization code with PKCE, OpenID Connect]
  reason: >-
    Delegated sign-in is the most common identity integration worldwide, and
    the current best practice has dropped the implicit flow in favor of code plus PKCE.
  reason_ja: >-
    委任型サインインは世界で最も一般的な認証連携。現在のベストプラクティスはインプリシットフローをやめ、認可コードと PKCE を使う。
  relates_to:
    - name: authentication
      because: The external identity still has to map to a local account safely.
    - name: secrets-management
      because: The client secret and refresh tokens are credentials to store securely.
---

# OAuth and OIDC

## Steps

1. Use the authorization code flow with PKCE for every client type. Do not use the implicit flow or the password grant.
2. Use the provider's maintained library or a certified client library.
3. Send and verify `state` against CSRF, and `nonce` for OIDC ID tokens.
4. Register exact redirect URIs. Do not accept a redirect URI from the request.
5. Validate ID tokens: signature from the provider's keys, `iss`, `aud`, `exp`, and `nonce`.
6. Request the smallest scopes the feature needs.
7. Link accounts by the provider's stable subject (`sub`) plus issuer, not by email alone, unless the provider marks the email verified and the product accepts that.
8. Store refresh tokens encrypted and server-side.

## Done when

The flow uses code plus PKCE, tokens are fully validated, and a changed `state` or redirect is refused.
