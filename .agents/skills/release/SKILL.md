---
name: release
description: "Deploy safety and operations: configuration, environment variables, health checks, logging, alerts, feature flags, rollback. Use before shipping or when changing infrastructure."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Release

- Validate all configuration at startup and fail fast. Keep `.env.example` current.
- Same artifact through staging and production. Migrations run before the code that needs them and stay compatible with the previous version.
- Put risky features behind a flag, roll out in stages, and write the rollback step before deploying.
- Health and readiness checks, error tracking with release version, structured logs with request id.
- Alert on error rate, p95 latency, queue or sync lag, database connections and third-party spend.
- Do not deploy, run production migrations or change infrastructure yourself; prepare the change for a human to approve.

## Done when
State the rollback step and which alerts would reveal a bad release.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
