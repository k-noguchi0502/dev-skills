---
name: ci-pipeline-hardening
description: >-
  Harden CI/CD workflows: least-privilege tokens, pinned actions, protected
  secrets, and no untrusted code running with write access. Use when editing
  GitHub Actions, GitLab CI, or other pipeline definitions, or adding a deploy step.
license: MIT
metadata:
  practices: [SLSA, least-privilege CI tokens, pinned dependencies]
  reason: >-
    Pipelines hold deploy keys and publish rights, and they run code from pull
    requests. That combination makes them a high-value supply-chain target.
  reason_ja: >-
    パイプラインはデプロイ鍵と公開権限を持ち、プルリクエストのコードを実行する。その組み合わせがサプライチェーン攻撃の高価値な標的になる。
  relates_to:
    - name: secrets-management
      because: Pipeline secrets need the same scoping and rotation.
    - name: ci-failure
      because: Fixing a red check must not loosen permissions to get green.
---

# CI pipeline hardening

## Steps

1. Set default token permissions to read-only. Grant write per job only where needed.
2. Pin third-party actions and images to a full commit SHA or digest, not a moving tag.
3. Do not run untrusted pull request code in a context that has secrets or write tokens (for example `pull_request_target` checking out the PR head).
4. Do not interpolate untrusted event fields (titles, branch names, comments) directly into shell commands. Pass them through environment variables and quote them.
5. Scope deploy secrets to protected branches and environments with required reviewers.
6. Prefer short-lived cloud credentials via OIDC federation over long-lived keys.
7. Build release artifacts in CI and publish provenance or signatures if the ecosystem supports it.

## Done when

Jobs have the least permissions they need, actions are pinned, and no untrusted input reaches a shell or a secret.
