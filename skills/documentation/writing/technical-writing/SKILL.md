---
name: technical-writing
description: >-
  Write the README, changelog, or doc change a reader uses to do one task.
  Use when editing documentation, a changelog, a runbook, or comments that
  explain a public boundary.
license: MIT
metadata:
  practices: [task-based documentation]
  reason: >-
    Readers arrive to do a task, in more than one time zone, often without the
    author online. A document that starts from the task is what they can use.
  reason_ja: >-
    読み手は作業をするために来る。タイムゾーンは違い、作者はオンラインとは限らない。作業から始まる文書が、その人が使える文書。
  relates_to:
    - name: architecture-decision
      because: A decision record is one kind of document. A task doc does not replace it.
    - name: pull-request
      because: The request summarizes the change. The changelog or guide is what remains after merge.
---

# Technical writing

## Steps

1. Name the reader and the task in the first lines. Remove a history of how the code used to work unless the reader must migrate.
2. Put the command or the step before the explanation. Use the paths and flags the repository actually has.
3. A changelog entry says what changed and what the reader must do. It is not a commit list.
4. A comment explains a constraint the next editor cannot see from the code. Do not comment the assignment itself.
5. If a step can fail, say the failure the reader will see and the one next action.

## Done when

Someone who did not write the change can finish the task from the document without asking.
