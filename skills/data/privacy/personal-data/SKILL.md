---
name: personal-data
description: >-
  Collect, store, use, and delete personal data by minimization, purpose,
  retention, and access rules. Use when adding fields about people, analytics,
  exports, logs with user data, or account deletion.
license: MIT
metadata:
  practices: [data minimization, privacy by design, GDPR principles]
  reason: >-
    Privacy laws differ by country (GDPR, CCPA, APPI, LGPD), but they share the
    same engineering core: collect less, know why, protect it, and delete it on schedule.
  reason_ja: >-
    プライバシー法は国ごとに違う（GDPR、CCPA、個人情報保護法、LGPD）が、工学的な中核は共通。少なく集め、目的を知り、守り、期限どおりに消す。
  relates_to:
    - name: security-logging
      because: Logs are a data store and must not collect more personal data than needed.
    - name: database-migration
      because: Retention and deletion change stored data over time.
    - name: cryptography-use
      because: Sensitive fields may need encryption at rest.
---

# Personal data

Engineering guidance, not legal advice. Follow the product's privacy policy and counsel where they exist.

## Steps

1. For each new field about a person, write its purpose. Do not collect it if there is none.
2. Classify sensitivity (contact, financial, health, government ID, location). Sensitive data needs stronger access and possibly encryption at rest.
3. Limit access in code and in operations to roles that need it.
4. Define retention and implement deletion: account deletion removes or anonymizes the data in the main store, derived stores, and caches. Backups age out on schedule.
5. Keep personal data out of logs, analytics events, URLs, and error trackers, or mask it.
6. Support export and correction if the product promises them.
7. Use test data that is synthetic, not copied production data.

## Done when

Each new personal field has a purpose, a retention rule, and restricted access, and it does not leak into logs or analytics.
