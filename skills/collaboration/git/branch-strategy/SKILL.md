---
name: branch-strategy
description: >-
  Choose a branch lifetime that matches how the team integrates, and name the
  branch from the change. Use when creating a branch, deciding between trunk
  and long-lived branches, or cleaning up stale work.
license: MIT
metadata:
  practices: [trunk-based development]
  reason: >-
    Integration cost is paid worldwide either in small trunk merges or in
    long-lived branch merges. Picking the lifetime up front avoids both at once.
  reason_ja: >-
    統合のコストは、短いトランクへのマージか、長生きしたブランチのマージのどちらかで払う。寿命を先に決めると両方を同時に払わずに済む。
  relates_to:
    - name: pull-request
      because: The request is the integration point, so its size follows the branch lifetime.
    - name: release-versioning
      because: A release branch exists to stabilize a version, not to hide unfinished work.
---

# Branch strategy

## Choose

- Default to a short branch off the default branch, one change, opened as a pull request the same day work starts.
- Use a release branch only to freeze a version that is already integrated. Fixes land on the default branch first and are cherry-picked.
- Do not open a long-lived feature branch to avoid review. Split the change or hide it behind a flag.

## Name

`type/short-topic`, using the same type as the commit. Do not encode a ticket number alone. Do not reuse a merged branch name.

## Done when

The branch has one purpose, a name that says it, and a plan to merge before the diff becomes a second project.
