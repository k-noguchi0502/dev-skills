---
name: release-versioning
description: >-
  Pick a semantic version bump from the caller-visible change and write the
  release notes from that bump. Use when tagging a release, publishing a
  package, or deciding major, minor, or patch.
license: MIT
metadata:
  practices: [Semantic Versioning]
  reason: >-
    Package registries and lockfiles across ecosystems treat version numbers
    as a compatibility contract. Semantic Versioning is that contract.
  reason_ja: >-
    どの生態系のレジストリもロックファイルも、バージョン番号を互換性の契約として扱う。Semantic Versioning がその契約。
  relates_to:
    - name: commit-message
      because: Commit types are evidence for the bump, not a substitute for reading the public diff.
    - name: database-migration
      because: A migration that readers cannot ignore is a compatibility break even when the code version looks minor.
---

# Release versioning

## Bump

Compare what a caller can observe.

- Patch: a fix that keeps every existing call valid.
- Minor: a new capability that keeps every existing call valid.
- Major: an existing call, file, or stored shape must change. For a pre-1.0 module the project already treats as unstable, follow that project's rule and say so.

## Notes

List, for each bump since the previous tag: what changed, who must act, and the migration step if anyone must act. Do not paste the commit log.

## Done when

The number matches the public diff, and a caller can upgrade or stop from the notes alone.
