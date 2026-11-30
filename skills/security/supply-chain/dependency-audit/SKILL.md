---
name: dependency-audit
description: >-
  Audit dependencies for known vulnerabilities, license problems, and risky
  packages before adding or after alerts. Use when adding a new package,
  responding to a vulnerability alert, or producing an SBOM.
license: MIT
metadata:
  practices: [software composition analysis, SBOM, lockfiles]
  reason: >-
    Most code in a modern application comes from dependencies. Typosquatting,
    abandoned packages, and known CVEs enter through a single install command.
  reason_ja: >-
    現代のアプリのコードの大半は依存関係から来る。タイポスクワッティング、放置されたパッケージ、既知の CVE は、一つのインストールコマンドから入る。
  relates_to:
    - name: dependency-update
      because: The fix for an audited vulnerability is usually a version bump.
    - name: vulnerability-triage
      because: An alert needs a reachability and severity decision, not just a bump.
    - name: container-image
      because: Base images carry their own dependencies to audit.
---

# Dependency audit

## Before adding a package

1. Check that the exact name is the intended package. Look for look-alike names.
2. Check maintenance: recent releases, maintainers, issue response, and download base.
3. Check the license against the project's policy.
4. Prefer the standard library or an existing dependency when it already covers the need.

## Continuously

1. Commit the lockfile and install from it in CI.
2. Run the ecosystem audit tool (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`, OWASP Dependency-Check) or the repository's scanner.
3. Generate an SBOM (CycloneDX or SPDX) for releases if the project ships artifacts.
4. Disable install scripts for packages that do not need them where the package manager allows it.

## Done when

New packages are intentional and licensed, the lockfile is committed, and audit findings are either fixed or triaged with a reason.
