---
name: dependency-update
description: >-
  Upgrade a dependency by reading its changelog, running the tests that cover
  your use, and keeping the bump separate. Use when bumping a library, a
  framework, a base image, or a lockfile.
license: MIT
metadata:
  practices: [dependency upgrade]
  reason: >-
    Registries publish breaking notes and security fixes on their own schedule.
    A single-purpose bump is how every ecosystem reviews that outside change.
  reason_ja: >-
    レジストリは破壊的変更とセキュリティ修正を独自の日程で出す。目的を一つにした更新が、その外部変更をレビューするやり方。
  relates_to:
    - name: secure-change
      because: The question is what new code entered the build, and whether a security fix is the point of the bump.
    - name: dependency-audit
      because: Check what the new version brings in before trusting it.
    - name: test-design
      because: The tests that must pass are the ones that exercise how this repo calls the dependency.
---

# Dependency update

## Steps

1. Say why this bump exists: a fix you need, a security release, or staying inside the project's supported range. Do not mix it with an unrelated feature.
2. Read the changelog between the installed version and the target. List the breaks that touch APIs this repository calls.
3. Bump the manifest and the lockfile with the project's tool. Do not hand-edit resolved hashes.
4. Adapt call sites the changelog names. Keep behavior the same unless the bump's purpose is a behavior change.
5. Run the tests and the build that exercise the dependency. If a transitive bump moved too, name it in the pull request.

## Done when

The diff is the bump plus the required call-site changes, and the notes say which changelog items you acted on.
