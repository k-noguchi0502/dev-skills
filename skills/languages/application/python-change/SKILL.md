---
name: python-change
description: >-
  Change Python while matching the file's existing style, types, and test
  runner. Use when editing Python modules, packages, scripts, or pyproject
  configuration.
license: MIT
metadata:
  practices: [Python change]
  reason: >-
    Python is a default language for services, data, and automation across
    regions. The durable habit is to extend the environment the repo already uses.
  reason_ja: >-
    Python はサービス、データ、自動化で地域を問わず使われる。残る習慣は、リポジトリが既に使っている環境を広げること。
  relates_to:
    - name: test-design
      because: New behavior needs a test the repo's runner already collects.
    - name: error-handling
      because: A bare except hides the cause. Catch the failure you can act on.
---

# Python change

## Steps

1. Match the file: quotes, import layout, dataclasses versus dicts, and sync versus async. Do not reformat unrelated code.
2. Type new public functions. If the repo has no type checker, still annotate boundaries you add.
3. Use the standard library when it already does the job. Add a dependency only through the project's manifest.
4. Raise or return the failure with its cause. Do not use a bare `except` or `except Exception` that then continues.
5. Run the repo's test command for the affected tests. Use pytest if the repo already does. Do not invent a second runner.

## Done when

The change follows the file you edited, and the existing test command covers the new behavior.
