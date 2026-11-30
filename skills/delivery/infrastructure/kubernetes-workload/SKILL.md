---
name: kubernetes-workload
description: >-
  Define Kubernetes workloads with resource requests, probes, a restricted
  security context, and safe rollout settings. Use when writing or changing
  Deployments, StatefulSets, Helm charts, or Kustomize overlays.
license: MIT
metadata:
  practices: [Pod Security Standards, readiness and liveness probes]
  reason: >-
    Kubernetes is the common runtime for containerized services. Missing
    requests, probes, and security context are the defaults that cause outages and privilege leaks.
  reason_ja: >-
    Kubernetes はコンテナ化されたサービスの共通の実行環境。リクエスト、プローブ、セキュリティコンテキストの欠落が、障害と権限漏れを起こす既定値。
  relates_to:
    - name: container-image
      because: The image must run as non-root for the security context to hold.
    - name: observability
      because: Probes and metrics tell the platform and operators whether the workload is healthy.
    - name: deployment-rollback
      because: Rollout strategy and revision history are how Kubernetes rolls back.
    - name: gke-basics
      because: GKE workloads start from Google's own cluster guidance.
---

# Kubernetes workload

## Steps

1. Set CPU and memory requests from observed usage, and a memory limit.
2. Add a readiness probe for traffic and a liveness probe only for real deadlock detection. Add a startup probe for slow starts.
3. Security context: `runAsNonRoot`, `allowPrivilegeEscalation: false`, drop all capabilities, read-only root filesystem where possible, and the `restricted` Pod Security Standard.
4. Use a dedicated service account with only the permissions the workload needs. Disable token mounting if unused.
5. Rollout: `maxUnavailable` and `maxSurge` that keep capacity, a PodDisruptionBudget, and graceful shutdown handling SIGTERM.
6. Config from ConfigMaps, secrets from Secrets or an external secret operator, never inline in manifests.
7. Pin image tags to versions or digests, not `latest`.

## Done when

The workload has requests, probes, a restricted security context, and a rollout that keeps it available.
