---
name: secrets-management
description: >-
  Keep credentials, API keys, and private keys out of source, images, and logs,
  load them at runtime, and rotate them after exposure. Use when adding a new
  credential, configuring an environment, or when a secret was committed or
  printed.
license: MIT
metadata:
  practices: [secret stores, rotation, secret scanning]
  reason: >-
    Leaked credentials in repositories are among the most common causes of
    breaches. Deleting the line does not help once it is in history; rotation does.
  reason_ja: >-
    リポジトリに漏れた資格情報は、侵害の最も多い原因の一つ。履歴に入った後は行を消しても意味がなく、ローテーションが必要。
  relates_to:
    - name: ci-pipeline-hardening
      because: Pipelines hold the most powerful credentials.
    - name: security-logging
      because: Logs are a common place secrets leak.
    - name: infrastructure-as-code
      because: State files and variables can contain secrets.
---

# Secrets management

## Steps

1. Load secrets at runtime from the environment or the project's secret store. Never from a committed file.
2. Commit an example file with placeholder names only. Add the real file pattern to the ignore list.
3. Do not bake secrets into container images, frontend bundles, or mobile apps. Anything shipped to a client is public.
4. Give each service its own credential with the least privilege it needs, and prefer short-lived credentials from workload identity.
5. If a secret was committed, pushed, or printed: rotate it first, then clean up. Removing it from history is secondary.
6. Redact secrets in logs and error messages.
7. Enable the repository's secret scanning if available.

## Done when

The diff contains no real secret, the code reads the secret from runtime configuration, and any exposed secret has been rotated.
