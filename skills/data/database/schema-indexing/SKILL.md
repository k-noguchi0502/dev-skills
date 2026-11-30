---
name: schema-indexing
description: >-
  Design tables, constraints, and indexes from the queries that will run and
  the invariants the data must keep. Use when creating a table, adding an index,
  choosing column types, fixing slow queries caused by missing indexes, or
  hiding rows with a soft delete.
license: MIT
metadata:
  practices: [constraints in the database, composite indexes]
  reason: >-
    Application checks are bypassed by scripts, races, and other services.
    Constraints and indexes in the database are what keep data correct and queries fast.
  reason_ja: >-
    アプリ側の検査は、スクリプト、競合、別のサービスによって迂回される。データベースの制約とインデックスが、データを正しく、クエリを速く保つ。
  relates_to:
    - name: database-migration
      because: Schema and index changes ship as migrations.
    - name: sql-query
      because: Indexes are chosen from the queries that run.
    - name: performance-change
      because: An index is a performance change and should be measured.
    - name: money
      because: An amount column uses a minor unit and a currency, not a binary float.
---

# Schema and indexing

## Steps

1. Write down the queries the feature will run (filters, joins, sort order) before choosing indexes.
2. Enforce invariants in the schema: `NOT NULL`, foreign keys, `UNIQUE`, and `CHECK` constraints.
3. Choose precise types. Amounts follow the money skill. Instants follow the time-handling skill. Text has a length that matches the value.
4. Index for the queries: composite indexes ordered by equality columns first, then range or sort columns. Every foreign key used in joins usually needs an index.
5. Do not add indexes speculatively. Each one costs write time and storage.
6. Build indexes on large tables with the database's online or concurrent option.
7. Check the plan uses the index after creating it.
8. A soft delete is a column every query includes. The unique constraint covers the active rows, so deleting a row does not block creating it again. Do not remember the filter in only some queries.

## Done when

Invariants are database constraints, each new query has a supporting index, and no unused index was added.
