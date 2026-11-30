---
name: deployment-rollback
description: >-
  Deploy with a progressive rollout and a tested way back: health checks,
  canary or staged traffic, and a rollback that does not depend on new data.
  Use when planning a deploy, changing deploy configuration, or a release went wrong.
license: MIT
metadata:
  practices: [canary releases, blue-green deployment]
  reason: >-
    Every deploy can fail in production in ways tests did not predict. Knowing
    how to go back before going forward is what keeps a bad deploy short.
  reason_ja: >-
    どのデプロイも、テストが予想しなかった形で本番で失敗しうる。進む前に戻り方を知っていることが、悪いデプロイを短く終わらせる。
  relates_to:
    - name: feature-flag
      because: Turning a flag off is often faster than a binary rollback.
    - name: database-migration
      because: A rollback only works if the schema still supports the previous version.
    - name: incident-response
      because: Rollback is the most common mitigation during an incident.
---

# Deployment and rollback

## Steps

1. Before deploying, write the rollback: the command or button, and who can run it.
2. Check compatibility: can the previous version run against the current schema, config, and message formats? If not, split the change.
3. Roll out progressively: canary, a percentage, or one region first, watching error rate and latency.
4. Use readiness and liveness checks so bad instances do not receive traffic.
5. Define the stop signal in advance: which metric and threshold trigger rollback.
6. Roll back first, investigate second, when the signal fires.
7. Record what was deployed and when, so incidents can be matched to changes.

## Done when

The rollback path is written and compatible with the current data, and the rollout watches a defined signal.
