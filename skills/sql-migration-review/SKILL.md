---
name: sql-migration-review
description: Review a database schema migration for data loss, locking, rollback and compatibility problems before it runs in production. Use when a migration file is added or the user asks if a migration is safe.
---

# SQL migration review

## Steps

1. Identify the database engine and version, and the migration tool (Alembic, Rails, Flyway, Prisma, Knex, Django, raw SQL).
2. Read the migration and its downgrade/rollback, if any.
3. Check each operation against these risks:
   - **Data loss**: `DROP COLUMN/TABLE`, narrowing a type, adding `NOT NULL` without a default/backfill.
   - **Locking**: operations that take long exclusive locks on big tables (e.g. adding an index without `CONCURRENTLY` in Postgres, adding a column with a volatile default in old versions, table rewrites in MySQL).
   - **Deploy compatibility**: old code must keep working while the new schema is live. Prefer expand -> migrate -> contract: add new column, dual-write, backfill, switch reads, drop later.
   - **Backfills**: batch them; never one giant `UPDATE`; make them idempotent and resumable.
   - **Rollback**: is the downgrade real, or does it silently lose data? Say so if irreversible.
   - **Constraints and indexes**: foreign keys have indexes; unique constraints won't fail on existing duplicates (check with a query).
4. Suggest verification queries to run on a production-like copy (row counts, duplicate checks).

## Output

Verdict (Safe / Safe with changes / Unsafe), then findings with the exact statement, the risk, and a safer rewrite.
