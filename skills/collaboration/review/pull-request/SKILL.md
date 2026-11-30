---
name: pull-request
description: >-
  Open a pull request whose title, summary, and test notes let a reviewer
  decide without reconstructing the diff. Use when creating or editing a pull
  request, merge request, or review request.
license: MIT
metadata:
  practices: [pull request]
  reason: >-
    GitHub, GitLab, and Bitbucket all review through a request that outlives
    the conversation, so the request itself has to carry the decision.
  reason_ja: >-
    GitHub、GitLab、Bitbucket はいずれも、会話が終わった後も残るリクエストでレビューする。判断材料はその本文に書く。
  relates_to:
    - name: commit-message
      because: Reviewers trace the request through the commit intents inside it.
    - name: code-review
      because: The request is the artifact the review checklist is applied to.
---

# Pull request

## Steps

1. State the problem in one sentence a teammate can verify in the product, not in the diff.
2. Summarize the approach in under five lines. Name the alternative you did not take when one was real.
3. List how you tested: the command, the case, and the result. If you could not run a check, say which one and why.
4. Call out risk: migrations, public API, permissions, feature flags, and anything a rollback would miss.
5. Keep the title imperative and specific. Do not repeat the commit list in the title.

## Done when

A reviewer can accept or reject from the text plus a spot check, without asking what the change is for.
