---
name: security-logging
description: >-
  Record security-relevant events (authentication, authorization failures,
  privilege changes, data export) with enough context for investigation and
  without secrets or excess personal data. Use when adding audit logs, admin
  actions, or monitoring for abuse.
license: MIT
metadata:
  practices: [audit logging, OWASP logging guidance]
  reason: >-
    Insufficient logging is why many breaches are found months late. The
    opposite mistake, logging tokens and personal data, creates a new leak.
  reason_ja: >-
    ログの不足が、多くの侵害が数か月遅れて見つかる理由。逆に、トークンや個人データを記録する誤りは新しい漏洩を作る。
  relates_to:
    - name: observability
      because: Security events ride on the same logging pipeline.
    - name: personal-data
      because: Logs are a data store subject to minimization and retention.
---

# Security logging

## Record

- Sign-in success and failure, MFA changes, password resets.
- Authorization denials.
- Role, permission, and ownership changes.
- Admin actions and impersonation.
- Bulk export or deletion of data.

## Each event

Who (user and tenant ID), what action, which object, when (UTC), from where (IP or client ID), and the outcome.

## Never record

Passwords, tokens, session IDs, API keys, full card numbers, or full request bodies that may contain them. Mask or hash identifiers where the product's privacy rules require it.

## Steps

1. Use the project's structured logger with a distinct event name or category for security events.
2. Make audit records append-only for the application and keep them for the retention the project defines.
3. Treat logged user input as data: escape or structure it so it cannot forge log lines.

## Done when

The new security-relevant action produces a structured event a reviewer can follow, and no secret appears in it.
