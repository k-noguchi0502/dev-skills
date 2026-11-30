---
name: bulk-import
description: >-
  Import a file or an outside feed row by row, with a stable key and a report
  of the rows that failed. Use when adding a CSV upload, a spreadsheet import,
  or a sync from another system.
license: MIT
metadata:
  practices: [idempotent import, row-level rejection]
  reason: >-
    A file from outside the system is untrusted and usually run twice. A second
    run must not duplicate rows, and one bad row must not hide which row failed.
  reason_ja: >-
    外から来たファイルは信用できず、たいてい二度走る。再実行で行が増えてはならず、壊れた一行が、どの行が失敗したかを隠してはならない。
  relates_to:
    - name: input-validation
      because: Each row is untrusted input and needs the same allowlist schema as a request.
    - name: background-job
      because: A large file outlives the request, so the worker imports it and the request returns a status.
    - name: personal-data
      because: A row about a person follows the same collection and deletion rules as a form.
    - name: money
      because: Amount columns in the file use a minor unit and a currency, not a float parsed from text.
---

# Bulk import

## Steps

1. Cap the file size and the row count before parsing. Reject unexpected columns. The file is not a trusted export from this system.
2. Validate each row with an explicit schema before writing it. The error names the row number and the field. A bad row does not discard rows that already passed, unless the caller asked for one transaction.
3. Give the import a stable key (a column the source already has, or a hash of the natural key). Running the same file again skips rows already applied. It does not insert duplicates.
4. Do not log the row. Personal data in the file follows the personal-data skill.
5. Put a large file on the background-job path. The request stores the file, records the intent, and returns a status the caller can check.
6. Parse amounts with the money skill and instants with the time-handling skill. Do not leave them as untyped strings in the table.

## Done when

A second run of the same file changes nothing, a bad row is reported with its number, and the request that accepted a large file did not parse it inline.
