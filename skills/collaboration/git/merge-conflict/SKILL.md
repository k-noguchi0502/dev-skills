---
name: merge-conflict
description: >-
  Resolve merge and rebase conflicts by understanding both sides' intent, then
  verify with tests. Use when a merge, rebase, or cherry-pick stops with
  conflicts, or a pull request reports conflicts with its base.
license: MIT
metadata:
  practices: [three-way merge, rebase]
  reason: >-
    Conflicts happen wherever people change the same code. Picking "ours" or
    "theirs" without reading the other side silently drops someone's change.
  reason_ja: >-
    同じコードを複数人が変えれば衝突は起きる。相手側を読まずに一方を選ぶと、誰かの変更が黙って消える。
  relates_to:
    - name: branch-strategy
      because: Short branches produce fewer and smaller conflicts.
    - name: test-design
      because: Tests are how you prove both intents survived the merge.
---

# Merge conflict

## Steps

1. List conflicted files. For each hunk, read the base, your side, and their side (`git diff`, or `merge.conflictStyle=zdiff3`).
2. State each side's intent in one sentence. Look at the commit that introduced their change if unclear.
3. Write a result that keeps both intents. Take one side whole only when the other change is truly superseded.
4. Check for semantic conflicts beyond the markers: renamed functions, moved code, changed signatures used elsewhere.
5. Regenerate generated files and lockfiles with the tool instead of hand-merging them.
6. Build and run the tests for the affected area before continuing the merge or rebase.
7. Do not force-push a shared branch without agreement.

## Done when

No conflict markers remain, both intents are present, and the build and affected tests pass.
