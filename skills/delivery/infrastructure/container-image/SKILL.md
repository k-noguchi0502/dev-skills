---
name: container-image
description: >-
  Build small, reproducible, non-root container images with pinned bases and
  multi-stage builds. Use when writing or changing a Dockerfile or Containerfile,
  choosing a base image, or reducing image size and vulnerabilities.
license: MIT
metadata:
  practices: [multi-stage builds, minimal base images, non-root users]
  reason: >-
    Containers are the default packaging for services. Large root images with
    build tools and secrets inside widen the attack surface and slow every deploy.
  reason_ja: >-
    コンテナはサービスの標準的な梱包形式。ビルドツールや秘密を含む大きな root イメージは、攻撃面を広げ、デプロイを遅くする。
  relates_to:
    - name: dependency-audit
      because: Base images carry packages with their own vulnerabilities.
    - name: secrets-management
      because: Secrets must not be baked into image layers.
    - name: kubernetes-workload
      because: The image runs under the workload's security context.
---

# Container image

## Steps

1. Pin the base image by version and, where the project does, by digest. Prefer a minimal or distroless base.
2. Use multi-stage builds: compile in a builder stage, copy only the artifact to the runtime stage.
3. Order layers so dependency installs cache: copy manifests, install, then copy source.
4. Add a `.dockerignore` that excludes `.git`, local env files, and build output.
5. Run as a non-root user and do not require writable root filesystems.
6. Never put secrets in `ENV`, `ARG`, or copied files. Use build secrets or runtime injection.
7. Define a healthcheck or rely on the orchestrator's probes.
8. Scan the image with the project's scanner.

## Done when

The runtime image has no build tools or secrets, runs as non-root, and is built from a pinned base.
