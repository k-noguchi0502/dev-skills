---
name: runtime-config
description: >-
  Load one typed configuration at startup and refuse to serve when a required
  value is missing. Use when adding an environment variable, a settings file,
  or a value that differs by deployment.
license: MIT
metadata:
  practices: [fail-fast configuration]
  reason: >-
    A missing setting found on the first real request is an incident. The
    process can check the whole configuration before it accepts traffic.
  reason_ja: >-
    最初の本番リクエストで見つかる設定漏れは障害である。トラフィックを受ける前に、プロセスは設定全体を確認できる。
  relates_to:
    - name: secrets-management
      because: Credentials are secrets loaded from a store. Other settings are not secrets.
    - name: error-handling
      because: Invalid configuration is a startup failure, not an error swallowed on a request.
    - name: process-lifecycle
      because: The process reads configuration before it becomes ready for traffic.
---

# Runtime configuration

## Steps

1. Load one typed object at startup. If a required value is missing or has the wrong shape, log the name of the setting and exit. Do not serve.
2. Take secrets from the store in the secrets-management skill. A non-secret setting may be logged by name. A secret value is never logged.
3. Give a default only to a value that is safe in every environment. A production URL, a bucket, or anything that charges money has no silent default.
4. Read the object. Do not compare a raw environment string inside handlers.
5. Use the same names in every environment. A new required setting fails the process in CI or at startup, not as a 500 after deploy.

## Done when

Starting the process with a required setting removed exits before it accepts a request, and no secret value appears in the log.
