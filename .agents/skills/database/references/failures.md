# Database failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Anyone can read a table | Row level security with policies on every exposed table | Query as anonymous and as another user |
| Too many connections | Pooler for serverless; reuse one client | Count connections under load |
| Fast locally, slow live | Index real filters and policy columns; no N+1 | Explain plan on production-sized data |
| Migration locks the site | Lock timeout, concurrent index, batched backfill | Rehearse on a copy |
| Old code breaks during rollout | Expand then contract | Run old code against new schema |
| Duplicate rows | Unique constraint, not check then insert | Concurrent inserts |
| Cross-store sync drifts | Persist resume token, idempotent upsert, reconcile job, alert on lag | Stop the worker then restart |
| Data gone | Backups with a tested restore | Restore drill |
