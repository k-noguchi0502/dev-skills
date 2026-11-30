---
name: incident-response
description: >-
  Respond to a production incident: mitigate first, communicate status, keep a
  timeline, and write a blameless review. Use when production is broken or
  degraded, an alert pages, or a security incident is suspected.
license: MIT
metadata:
  practices: [incident command, blameless postmortems]
  reason: >-
    Outages happen to every team. The practice that shortens them is the same
    worldwide: restore service first, communicate, and learn without blame.
  reason_ja: >-
    障害はどのチームにも起きる。それを短くするやり方は世界共通。まずサービスを戻し、伝え、責めずに学ぶ。
  relates_to:
    - name: deployment-rollback
      because: Rolling back the last change is the most common mitigation.
    - name: slo-alerting
      because: Alerts start incidents and SLOs define their impact.
    - name: vulnerability-triage
      because: A security incident also needs the vulnerability fixed and disclosed properly.
---

# Incident response

## During

1. Declare the incident and name one coordinator. Others take tasks from them.
2. Mitigate before root-causing: roll back, turn off a flag, scale, or fail over.
3. Communicate status on a fixed cadence to the agreed channel and status page: impact, what is being done, next update time.
4. Keep a timeline of observations and actions with timestamps.
5. For a suspected security incident, preserve logs and evidence, rotate exposed credentials, and follow the security contact path.

## After

1. Write a blameless review: impact, timeline, contributing causes, what went well, and what to change.
2. Turn changes into owned action items with dates.

## Done when

Service is restored, stakeholders were updated, and the review has owned follow-up actions.
