---
name: commit-message
description: >-
  Write commit messages with Conventional Commits: a type, an optional scope,
  an imperative subject, and a body that states why. Use when creating a
  commit, amending a message, or when the user mentions commits, git history,
  or conventional commits.
license: MIT
metadata:
  practices: [Conventional Commits]
  reason: >-
    People who share a repository recover intent from history, and Conventional
    Commits is the form Git hosts and release tooling already expect.
  reason_ja: >-
    リポジトリを共有する人は履歴から意図を復元する。Conventional Commits は Git ホスティングとリリースツールが既に期待する書式。
  relates_to:
    - name: pull-request
      because: A pull request is reviewed as the sequence of commit intents inside it.
    - name: release-versioning
      because: The commit type is what a semantic version bump is decided from.
    - name: gh
      because: GitHub CLI calls that open or update a pull request start from these commits.
---

# Commit message

## Steps

1. Read the staged diff and name the single behavior change. If the diff contains two behaviors, stop and split the commit.
2. Choose one type: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `build`, `ci`, `chore`. Use `feat` only for a user-visible capability and `fix` only for a user-visible correction.
3. Subject: `type(scope): imperative`, under 72 characters, no trailing period. Omit the scope when no area is clearer than the type.
4. Body: two to four sentences on why the change exists. Leave the body empty only when the subject already says that.
5. If callers must change, add a footer line `BREAKING CHANGE:` followed by what they must do.

## Done when

The subject names one change, the body says why, and the type would still be right a month later.
