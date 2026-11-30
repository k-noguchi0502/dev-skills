---
name: process-lifecycle
description: >-
  Separate readiness from liveness, and finish or release in-flight work on
  SIGTERM. Use when adding health checks, a shutdown hook, or a deploy that
  restarts the process.
license: MIT
metadata:
  practices: [graceful shutdown, readiness versus liveness]
  reason: >-
    A process killed mid-request drops that work, and a load balancer keeps
    sending traffic until readiness says to stop.
  reason_ja: >-
    処理の途中で殺されたプロセスはその仕事を落とす。レディネスが止まれと言うまで、ロードバランサはトラフィックを送り続ける。
  relates_to:
    - name: runtime-config
      because: Startup reads configuration before the process reports ready.
    - name: background-job
      because: Shutdown releases a job claim so another worker can finish it.
    - name: kubernetes-workload
      because: Probes and terminationGracePeriodSeconds are the cluster side of these checks.
    - name: observability
      because: A shutdown that drops work needs a log or metric an operator already watches.
---

# Process lifecycle

## Steps

1. Readiness means this process should receive traffic. Liveness means this process is wedged and should be restarted. Do not use one check for both. A dependency that is down fails readiness, not liveness.
2. On SIGTERM, mark the process not ready, stop accepting new work, and wait for in-flight work up to a bound. Then exit. A second signal may exit immediately.
3. Keep that bound shorter than the platform's grace period, such as `terminationGracePeriodSeconds` or the host's stop timeout.
4. A worker releases its claim on shutdown so another worker can take the job. Follow the background-job skill.
5. Run runtime-config before serving. A process with invalid configuration never becomes ready.

## Done when

After SIGTERM the process stops receiving new work, in-flight work finishes or is released, and a down dependency fails readiness without failing liveness.
