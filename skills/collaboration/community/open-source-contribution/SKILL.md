---
name: open-source-contribution
description: >-
  Prepare a contribution to a project you do not own: read its guidelines,
  keep the change focused, and explain it for maintainers. Use when opening
  an issue or a change against an upstream project, or when the user mentions
  open source contribution.
license: MIT
metadata:
  practices: [upstream contribution]
  reason: >-
    Maintainers across forges receive more changes than they can reconstruct.
    A contribution that follows the project's own guide is the one they can review.
  reason_ja: >-
    どのフォージのメンテナも、自分で再構成しきれない量の変更を受け取る。プロジェクト自身の案内に沿った貢献が、レビューできる貢献。
  relates_to:
    - name: pull-request
      because: The maintainer reads the request the same way an in-house reviewer does, with less context.
    - name: commit-message
      because: The project's commit form is part of accepting the change, not a local preference.
---

# Open source contribution

## Steps

1. Read the project's contributing file, issue template, and license. Follow them. If a change requires a contributor agreement the user has not accepted, stop and say so.
2. Search existing issues before opening a new one. An issue describes the behavior, the version, and a reproduction. It does not demand a deadline.
3. Keep the change to the behavior you named. Do not reformat the repository or upgrade unrelated dependencies.
4. Match the project's commit form, test command, and review thread. Answer the question that was asked.
5. Do not present copied code as original. If you adapt a snippet, keep the license notice the source requires.

## Done when

A maintainer can reproduce the issue or run the change with the project's own commands.
