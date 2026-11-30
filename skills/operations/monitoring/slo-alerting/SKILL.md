---
name: slo-alerting
description: >-
  Define service level objectives from user-visible behavior and alert on
  error-budget burn rather than on every metric. Use when adding alerts,
  defining SLOs or SLIs, or reducing alert noise.
license: MIT
metadata:
  practices: [SLOs and error budgets, burn-rate alerting]
  reason: >-
    Noisy alerts train on-call engineers to ignore pages. Alerts tied to what
    users experience are the SRE practice that keeps pages meaningful.
  reason_ja: >-
    うるさいアラートは当番のエンジニアに呼び出しを無視させる。利用者の体験に結び付いたアラートが、呼び出しを意味のあるものに保つ SRE の実践。
  relates_to:
    - name: observability
      because: SLIs are computed from the metrics and traces the service emits.
    - name: incident-response
      because: An alert is the start of an incident.
---

# SLO and alerting

## Steps

1. Pick SLIs users feel: request success rate, latency at a percentile, freshness of data.
2. Set an SLO with a window, for example 99.9% of requests succeed over 30 days. Agree on it with the owners.
3. Alert on error-budget burn rate over two windows (fast and slow burn), not on raw CPU or single errors.
4. Every paging alert must be actionable and link to a runbook. Non-urgent signals go to tickets or dashboards.
5. Review alerts that fired: delete or tune ones that did not lead to action.

## Done when

The service has an SLO based on user-visible behavior, pages fire on budget burn, and each page has a runbook.
