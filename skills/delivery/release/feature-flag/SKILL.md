---
name: feature-flag
description: >-
  Separate deploying code from releasing behavior with an explicit flag,
  default, and removal. Use when gating a rollout, hiding unfinished behavior,
  or deciding whether a change needs a flag.
license: MIT
metadata:
  practices: [feature flag]
  reason: >-
    Shipping the binary and exposing the behavior are different decisions.
    A flag with an owner and a removal point is how teams keep that split honest.
  reason_ja: >-
    バイナリを出すことと、挙動を見せることは別の決定。持ち主と撤去時点のあるフラグが、その分離を正直に保つ。
  relates_to:
    - name: database-migration
      because: Turn the new path on only after the expanded schema is deployed.
    - name: release-versioning
      because: A flag that changes a public default is a release note, not an invisible switch.
---

# Feature flag

## Use a flag when

The change can be deployed dark, turned on for part of traffic, and turned off without a rollback of the binary.

## Do not use a flag when

The change is a fix that every caller needs, or a migration step that old and new code must both understand. Those are not optional behavior.

## Steps

1. Name the flag for the behavior, not the ticket. Record the default, who turns it on, and the date or release when it is deleted.
2. Default off unless the project already treats this flag as a kill switch.
3. Keep one branch at the decision point. Do not scatter the same check through the call stack.
4. Test both values when both are supported.
5. Delete the flag and the dead branch in the change that finishes the rollout. Do not leave both paths as permanent code.

## Done when

You can say how the flag turns off, and which change removes it.
