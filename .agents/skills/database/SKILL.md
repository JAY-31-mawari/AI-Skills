---
name: database
description: "PostgreSQL, Supabase and MongoDB schemas, queries, indexes, migrations and sync. Use whenever stored data or a query changes."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Database standards

## Before changing anything
State the access patterns (what is read and written, how often, expected size). Read the current schema; never guess column or field names.

## PostgreSQL and Supabase
- Every change is a new migration file. Never edit an applied one. Include the rollback plan.
- Row level security on every table in an exposed schema, with explicit policies, tested as an allowed and a denied user. The service role key stays on the server.
- Put rules in the database: primary keys, foreign keys, NOT NULL, UNIQUE, CHECK. Use `timestamptz`, and `numeric` or integer minor units for money.
- Index foreign keys and real query filters. Confirm with `EXPLAIN (ANALYZE, BUFFERS)` on realistic data.
- Zero downtime changes go expand, backfill in batches, switch, then contract in a later release.
- `CREATE INDEX CONCURRENTLY` on existing tables, outside a transaction. Set `lock_timeout`.

## MongoDB
- Model around access patterns; no unbounded arrays. Apply `$jsonSchema` validators.
- Order compound indexes equality, sort, range. Verify with `explain()` that there is no `COLLSCAN`.
- Project only needed fields, paginate by key instead of large `skip`, set `maxTimeMS`.
- Build queries from validated values, never from raw request objects.

## Across two stores
Name one source of truth per field. Sync must be idempotent, resumable and monitored for lag.
## Done when
From the project root run `python .agents/skills/database/scripts/check_migrations.py supabase/migrations`. Apply migrations from empty on a disposable database.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
