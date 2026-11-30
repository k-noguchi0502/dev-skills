---
name: database-migration
description: >-
  Change a stored schema in expand and contract steps so the previous code
  keeps running during the rollout. Use when adding a migration, altering a
  table, or changing data that is already stored.
license: MIT
metadata:
  practices: [expand and contract]
  reason: >-
    Databases outlive a single deploy. Expand then contract is how teams ship
    a schema change without stopping readers and writers.
  reason_ja: >-
    データベースは一度のデプロイより長く生きる。展開してから収縮するのが、読み書きを止めずにスキーマを変えるやり方。
  relates_to:
    - name: release-versioning
      because: A stored-shape change is a compatibility decision, so the version and the notes have to mention it.
    - name: feature-flag
      because: The new code path is turned on only after the expanded schema is in place.
    - name: test-design
      because: Prove the old and new shapes with data, not by reading the migration text alone.
---

# Database migration

## Steps

1. Name the old shape and the new shape in one sentence each.
2. Expand: add the new column, table, or index in a way the current code can ignore. Backfill in batches if existing rows need a value. Do not rename or drop in this step.
3. Deploy code that writes both shapes and reads the new one when present. Ship that before any reader depends on the new shape alone.
4. Contract in a later change, after every running version ignores the old shape: drop the old column, stop the dual write, and remove the fallback.
5. Locks and time: if a statement rewrites a large table, split it or use the database's online form. State the lock you expect.

## Done when

A process running the previous release still reads and writes correctly after the expand migration.
