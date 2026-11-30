---
name: webhook-integration
description: >-
  Receive and send webhooks with signature verification, idempotent handling,
  fast acknowledgement, and retries. Use when integrating a payment, Git,
  messaging, or other provider's webhooks, or when the app sends webhooks to customers.
license: MIT
metadata:
  practices: [HMAC signatures, idempotent consumers]
  reason: >-
    Webhooks are the default integration pattern for SaaS providers. They are
    delivered at least once, out of order, from the internet, so every receiver needs the same defenses.
  reason_ja: >-
    Webhook は SaaS 連携の標準的な方式。インターネットから、少なくとも一回、順不同で届くため、受信側には同じ防御が要る。
  relates_to:
    - name: ssrf-prevention
      because: Sending webhooks to customer URLs is an outbound request to a user-chosen target.
    - name: error-handling
      because: Retries and failures must not drop or duplicate effects.
    - name: secrets-management
      because: Signing secrets are credentials.
---

# Webhook integration

## Receiving

1. Verify the provider's signature over the raw body with a constant-time compare, and check the timestamp to refuse replays.
2. Respond 2xx quickly after verification and enqueue the work. Do slow processing asynchronously.
3. Make handling idempotent: store the event ID and skip duplicates.
4. Do not assume order. Fetch the current state from the provider's API when order matters.
5. Ignore event types you do not handle, with a log entry.

## Sending

1. Sign each payload with a per-customer secret and include a timestamp and event ID.
2. Retry with exponential backoff and a cap. Disable endpoints that keep failing and tell the customer.
3. Apply SSRF protections to customer URLs.

## Done when

A forged or replayed request is rejected, a duplicate delivery has no second effect, and failures are retried with backoff.
