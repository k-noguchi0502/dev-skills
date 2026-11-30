---
name: code-review
description: >-
  Review a change for correctness, missing tests, and security-sensitive
  mistakes before commenting on style. Use when reviewing a pull request, a
  diff, or when the user asks for a code review.
license: MIT
metadata:
  practices: [code review]
  reason: >-
    Review is the shared gate in distributed teams. The useful order is the
    same everywhere: behavior first, then tests, then safety, then style.
  reason_ja: >-
    レビューは分散チームの共通の関門。見る順序はどこでも同じで、挙動、テスト、安全性、その後に体裁。
  relates_to:
    - name: pull-request
      because: The request text is the claim the diff has to match.
    - name: test-design
      because: A missing behavior test is a review finding, not a follow-up idea.
    - name: secure-change
      because: Authorization, input, and secrets are checked here before merge.
---

# Code review

## Order

1. Restate what the change claims to do. If the pull request text and the diff disagree, that is the first comment.
2. Walk the behavior. Look for the input that skips the new branch, the error that is swallowed, and the state that is written twice.
3. Check tests against the claim, not against the lines that changed. A test that repeats the implementation is not coverage.
4. Check boundaries: who is allowed to do this, what is persisted, what is logged, and what a client can send.
5. Comment on names and structure only after the above. Prefer one patch that fixes a real bug over a list of nits.

## Comment shape

- Lead with the failure or the question.
- Quote the smallest snippet that shows it.
- Say what change would resolve it.

## Done when

Every comment is either a defect, a missing proof, or an explicit approval of the claim.
