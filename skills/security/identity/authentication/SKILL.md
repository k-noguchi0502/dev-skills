---
name: authentication
description: >-
  Implement sign-in, sign-up, password reset, and multi-factor flows that do
  not leak which accounts exist and that resist guessing. Use when touching
  login, registration, account recovery, MFA, or API key issuance.
license: MIT
metadata:
  practices: [NIST SP 800-63B, OWASP authentication guidance]
  reason: >-
    Authentication flows are the most attacked endpoints of any public app.
    NIST and OWASP converge on the same rules: no enumeration, rate limits, MFA, and safe recovery.
  reason_ja: >-
    認証フローは公開アプリで最も攻撃される入口。NIST と OWASP の規則は一致している。列挙させない、回数制限、多要素認証、安全な回復。
  relates_to:
    - name: password-storage
      because: The credential check depends on how the password was stored.
    - name: session-management
      because: A successful sign-in creates the session that carries identity.
    - name: oauth-oidc
      because: Delegated sign-in replaces part of this flow and has its own checks.
    - name: rate-limiting
      because: Guessing is stopped by limits per account and per source.
---

# Authentication

## Steps

1. Use the project's identity library or provider. Do not write a new password or token scheme.
2. Return the same response and similar timing for an unknown account and a wrong password, at sign-in, sign-up, and reset.
3. Limit attempts per account and per source, with backoff. Do not lock accounts permanently in a way an attacker can trigger.
4. Reset tokens: random, single-use, short-lived, stored hashed, and invalidated after a password change.
5. Offer MFA, and require re-authentication for sensitive actions such as changing email, password, or MFA.
6. Rotate the session identifier on sign-in and invalidate other sessions on password change when the product expects it.
7. Log authentication events without passwords, tokens, or full secrets.

## Done when

Unknown and known accounts are indistinguishable from the outside, guessing is rate-limited, and recovery tokens cannot be reused.
