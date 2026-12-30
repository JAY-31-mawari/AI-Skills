---
name: product-build
description: "Entry point for building, changing, fixing or revamping any product feature, screen, API or schema. Use first for every software request, even a short one, without waiting to be asked."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Product build

Turn a request into a working, verified change without asking the user to name skills or steps.

## Route
Read every available skill that the change touches. If one is not available, continue and list it in the report as not applied.

| Change touches | Skill |
|---|---|
| Look, layout, motion, copy | ui-design |
| Components, routing, client state | frontend |
| Reading or writing server data | data-fetching |
| Endpoints, services, jobs, webhooks | backend |
| Schema, query, index, migration | database |
| Input, auth, secrets, user data | security |
| Any behaviour | testing |
| Config, deploy, logging, flags | release |

## Workflow
1. Read the repository: stack, structure, conventions, existing components and helpers. Reuse them.
2. Write a short plan: user flow, data contract, states, failure cases, files to change.
3. Make reasonable assumptions and record them. Ask only when a wrong guess would lose data, spend money, change who can access something, or waste most of the work.
4. Build one complete vertical slice at a time: schema, API, data hook, UI, tests.
5. Run each applied skill's check, then types, lint, tests and build.
6. Report: changes, assumptions, gate results, not verified, needs a human (auth, payments, personal data, destructive migrations, infrastructure).

## Revamps
Change only the layer asked for. A visual revamp keeps routes, data contracts and behaviour, and existing tests must pass unchanged. If the request needs a contract change, say so before making it.
