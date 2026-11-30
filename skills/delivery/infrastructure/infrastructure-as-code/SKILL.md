---
name: infrastructure-as-code
description: >-
  Change cloud infrastructure through reviewed code with a plan before apply,
  remote locked state, and least-privilege resources. Use when editing
  Terraform, OpenTofu, Pulumi, CloudFormation, or CDK code.
license: MIT
metadata:
  practices: [plan before apply, remote state with locking]
  reason: >-
    Infrastructure changes can delete data or open networks in one apply.
    Reviewing the plan, not just the code, is the shared safety step across tools.
  reason_ja: >-
    インフラの変更は一回の適用でデータを消したりネットワークを開いたりする。コードだけでなく実行計画をレビューすることが、ツールを問わない共通の安全手順。
  relates_to:
    - name: secrets-management
      because: State and variables can contain secrets.
    - name: deployment-rollback
      because: Infrastructure changes need a way back too.
    - name: access-control
      because: IAM policies are access control for infrastructure.
    - name: terraform-style-guide
      because: Terraform configuration follows HashiCorp's own style and workflow skills.
    - name: gcloud
      because: A Google Cloud change made with gcloud uses Google's own command skill.
---

# Infrastructure as code

## Steps

1. Change infrastructure only through code. Import manual resources before changing them.
2. Run the plan and read it. Call out any destroy or replace, especially of databases, buckets, and DNS.
3. Use remote state with locking and encryption. Never commit state files.
4. Pin provider and module versions.
5. Least privilege: IAM policies grant specific actions on specific resources. Storage is private by default, and network rules open only required ports and sources.
6. Protect critical resources from deletion (deletion protection, prevent-destroy lifecycle).
7. Pass secrets through the secret store, not plain variables in code.
8. Apply from CI after review, not from a laptop, when the project has that path.

## Done when

The reviewed plan matches the intent with no unexpected destroy, state is remote and locked, and new resources are private by default.
