---
name: backend
description: "Modular TypeScript backends: APIs, services, jobs, webhooks, outbound calls. Use when writing or changing server code."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Backend standards

## Layout
A modular monolith. A new engineer should find any behaviour from the tree alone.

```
src/
  modules/<domain>/
    <domain>.module.ts      wiring
    <domain>.routes.ts      paths and middleware
    <domain>.controller.ts  HTTP in and out, no business rules
    <domain>.service.ts     business rules
    <domain>.repository.ts  database access
    <domain>.schema.ts      input validation
    <domain>.types.ts
    <domain>.errors.ts
    index.ts                the only thing other modules import
  platform/{config,logger,database,http,auth}/
```

Keep the project's framework (NestJS, Fastify, Express). Follow this layout unless an established one already exists, then follow that and say so.

## Rules
- Dependencies point inward: controller, service, repository. No cycles between modules.
- Search for existing code before writing new code. Extract on the second real repetition; do not add abstractions for imagined needs.
- Validate every input with a schema. Return one error shape: `{ code, message, requestId }`, never stack traces.
- Typed domain errors, mapped to HTTP status in one place. No empty catches.
- Every outbound call has a timeout, bounded retries with backoff for idempotent operations only, and a defined failure result.
- Writes that may be retried take an idempotency key. Lists are paginated with a maximum size.
- Environment variables are read and validated once at startup in `platform/config`.
- Structured logs with a request id; no secrets or personal data. Health and readiness endpoints; graceful shutdown.
- Comments only explain why.

## Templates
- `assets/http-client.ts` for outbound calls: timeout, bounded retry with jitter for idempotent methods only.
- `assets/idempotency.ts` for writes that must happen once, backed by a unique key in the database.

## Done when
From the project root run `python .agents/skills/backend/scripts/check_structure.py src`. Run types, lint and tests.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
