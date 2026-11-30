---
name: refactoring
description: >-
  Change structure without changing behavior, in small steps protected by
  tests, kept separate from feature work. Use when cleaning up code, extracting
  modules, renaming, or preparing code for a new feature.
license: MIT
metadata:
  practices: [behavior-preserving refactoring, preparatory refactoring]
  reason: >-
    Refactoring mixed with behavior changes is hard to review and easy to
    break. Small, test-protected steps are how teams improve structure safely.
  reason_ja: >-
    挙動の変更と混ざったリファクタリングはレビューしにくく、壊しやすい。テストに守られた小さな手順が、構造を安全に改善するやり方。
  relates_to:
    - name: test-design
      because: Tests must pin behavior before structure changes.
    - name: code-review
      because: A pure refactor is reviewed for unchanged behavior.
    - name: commit-message
      because: Refactor commits use the refactor type and stay separate from features.
---

# Refactoring

## Steps

1. Name the goal: what will be easier after the change. Refactor only toward that.
2. Make sure tests cover the behavior you touch. Add characterization tests first if they do not.
3. Change in small steps (rename, extract, move, inline), running tests after each.
4. Keep refactoring and behavior changes in separate commits, ideally separate pull requests.
5. Use the editor's automated refactorings for renames and moves where available.
6. Do not expand scope to unrelated cleanup.
7. Remove dead code you made dead. Leave the rest for its own change.

## Done when

Tests pass unchanged, the diff changes structure only, and the stated goal is easier.
