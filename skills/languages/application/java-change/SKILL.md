---
name: java-change
description: >-
  Change Java or Kotlin on the JVM by closing resources, keeping nulls out of
  new public APIs, and using the repo's test runner. Use when editing JVM
  source, build files, or framework configuration in a Java or Kotlin project.
license: MIT
metadata:
  practices: [JVM change]
  reason: >-
    A large share of enterprise services still run on the JVM. The habits that
    travel are explicit resources, no new null in a public signature, and the build the repo already runs.
  reason_ja: >-
    企業向けサービスの大きな部分は今も JVM で動く。持ち運べる習慣は、リソースを明示し、公開シグネチャに新しい null を足さず、リポジトリのビルドを使うこと。
  relates_to:
    - name: error-handling
      because: Catching Exception to log and continue drops the failure the boundary should translate.
    - name: test-design
      because: JUnit or the repo's runner has to prove the behavior, not only that the project compiles.
---

# JVM change

## Steps

1. Match the file's style and the build tool already in the repo. Do not add a second framework for one change.
2. Close new closable resources with try-with-resources in Java, or the equivalent `use` block in Kotlin.
3. Do not add `null` as a new public return or parameter if the surrounding API uses `Optional`, objects, or non-null types. Follow that local choice.
4. Do not catch `Exception` or `Throwable` to log and continue. Catch the failure you can translate, or let it reach the boundary.
5. Run the repo's test task for the affected tests.

## Done when

The build the repository already uses is green, and new resources cannot leak on the failure path.
