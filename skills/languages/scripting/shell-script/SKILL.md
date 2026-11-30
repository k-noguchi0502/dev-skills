---
name: shell-script
description: >-
  Write shell scripts that fail fast, quote every expansion, and pass
  ShellCheck. Use when writing or editing Bash or POSIX sh scripts, Makefile
  recipes with shell logic, or CI steps.
license: MIT
metadata:
  practices: [ShellCheck, strict mode]
  reason: >-
    Shell glues builds, deploys, and CI together everywhere. Unquoted variables
    and ignored failures make those scripts delete the wrong files or report success after failing.
  reason_ja: >-
    シェルはどこでもビルド、デプロイ、CI をつなぐ。引用されない変数と無視された失敗が、誤ったファイルの削除や失敗後の成功報告を起こす。
  relates_to:
    - name: injection-prevention
      because: Unquoted or eval-ed input in shell is command injection.
    - name: ci-failure
      because: Many CI steps are shell, and their failures must surface.
    - name: ci-pipeline-hardening
      because: Untrusted event data must not be interpolated into CI shell.
---

# Shell script

## Steps

1. Start Bash scripts with `#!/usr/bin/env bash` and `set -euo pipefail`. Use `#!/bin/sh` only when the script is POSIX.
2. Quote every expansion: `"$var"`, `"$@"`, `"$(cmd)"`. Use arrays for argument lists.
3. Use `--` before user-supplied paths and arguments. Never `eval` input.
4. Make temp files with `mktemp` and clean them up with `trap`.
5. Check required tools and arguments at the top with a clear message.
6. Guard destructive commands: refuse empty variables in paths (`"${dir:?}"`).
7. Run ShellCheck and fix findings.
8. When logic grows beyond simple glue, move it into the project's main language.

## Done when

ShellCheck is clean, every expansion is quoted, and a failing command stops the script with a non-zero exit.
