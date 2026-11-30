---
name: sql-query
description: >-
  Write SQL that is parameterized, bounded, transaction-correct, and checked
  with the query plan. Use when writing raw SQL, ORM queries, reports, or
  fixing a slow or N+1 query.
license: MIT
metadata:
  practices: [parameterized queries, EXPLAIN plans, transactions]
  reason: >-
    SQL databases are the default store in most systems. Unbounded queries, N+1
    access, and string-built SQL are the repeat offenders in slow and insecure apps.
  reason_ja: >-
    多くのシステムで SQL データベースが標準の保存先。上限のないクエリ、N+1、文字列で組んだ SQL が、遅く安全でないアプリの常連。
  relates_to:
    - name: injection-prevention
      because: Every value in SQL must be a bound parameter.
    - name: schema-indexing
      because: A query is only fast if an index supports it.
    - name: concurrency
      because: Concurrent writes need the right transaction and locking choice.
---

# SQL query

## Steps

1. Bind every value as a parameter. Build dynamic identifiers only from an allowlist.
2. Select the columns you need. Add `LIMIT` or pagination to any query that can grow with data.
3. Avoid N+1: load related rows with a join or a single `IN` query, or the ORM's eager loading.
4. Wrap multi-statement changes that must succeed together in one transaction. Keep transactions short and do not call remote services inside them.
5. For read-modify-write races, use a conditional update, `SELECT ... FOR UPDATE`, or a unique constraint, as the project does.
6. Run `EXPLAIN` (or `EXPLAIN ANALYZE` on a safe copy) for new queries on large tables and check for full scans.
7. Scope by tenant or owner in the query itself where data is multi-tenant.

## Done when

The query is parameterized, bounded, uses an index on large tables, and is transactionally correct under concurrent use.
