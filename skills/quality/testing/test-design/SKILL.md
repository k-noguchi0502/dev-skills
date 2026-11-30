---
name: test-design
description: >-
  Add the smallest test that fails before the fix and proves the behavior a
  caller can observe. Use when adding tests, deciding what to test, or when a
  change has no proof of the behavior it claims.
license: MIT
metadata:
  practices: [test pyramid]
  reason: >-
    Fast tests at the boundary of a unit, fewer tests through the whole
    system. That shape is how teams keep a suite that still runs on every change.
  reason_ja: >-
    単位の境界では速いテストを厚く、システム全体は少なくする。変更のたびに回るテストスイートはそうやって保つ。
  relates_to:
    - name: code-review
      because: Review checks that the test proves the claim, not the implementation line.
    - name: database-migration
      because: A migration needs a test of the data shape before and after, not only of the SQL text.
---

# Test design

## Pick the layer

- Pure decision or transformation: a unit test with the inputs that matter, including the empty and the boundary value.
- Collaboration with a dependency you own: a test at that boundary with the real collaborator if it is cheap, a fake only if the real one is slow or remote.
- User-visible workflow: one path through the system. Do not duplicate every unit case there.

## Shape

1. Name the test for the behavior, not the method.
2. Arrange only the state the behavior reads.
3. Assert the observable result. Do not assert private call order unless the order is the behavior.
4. Make it fail by temporarily reverting the fix, then put the fix back. Skip this only when the test already failed on the current tree.

## Done when

The test would fail for the bug you mean, and it does not fail for an irrelevant rename.
