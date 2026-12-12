---
name: db-query-optimizer
description: SQL, PostgreSQL, and SQLite performance audit workflow covering EXPLAIN plans, composite indexing, N+1 elimination, and zero-downtime migrations.
version: 1.0.0
tags: [sql, database, sqlite, postgresql, performance]
---

# Database Query Optimizer Skill

Optimize queries based on execution plans, never guesswork.

## Optimization Checklist
1. **Inspect Execution Plan:** Run `EXPLAIN QUERY PLAN` (SQLite) or `EXPLAIN (ANALYZE, BUFFERS)` (PostgreSQL) to locate sequential scans, temp sorts, or huge row estimates.
2. **Composite Index Order:** Place equality predicates (`=`) first, range predicates (`>`, `<`, `BETWEEN`) second, and `ORDER BY` columns last (leftmost-prefix rule).
3. **Eliminate N+1 Queries:** Replace per-row queries inside loops with `JOIN`, `WHERE id IN (...)`, or batched fetches.
4. **Avoid `SELECT *` on Hot Paths:** Project only required columns to enable covering indexes and lower I/O.
5. **Safe Migrations:** Add nullable columns or `CREATE INDEX CONCURRENTLY` (PostgreSQL) first; backfill in batches; never lock large tables with blocking alters in peak traffic.
