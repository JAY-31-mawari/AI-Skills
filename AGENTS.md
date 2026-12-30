# Project instructions

Read this file before any change. Skills live in `.agents/skills/`.

## Tech stack (edit per project)
| Area | Choice |
|---|---|
| Language | TypeScript |
| Frontend | React with Vite |
| Server state | TanStack Query |
| Client state | Zustand |
| Styling | CSS variables and CSS Modules |
| Backend | Node with NestJS |
| Database | Supabase (Postgres), MongoDB Atlas |
| Auth | Supabase Auth |
| Tests | Vitest, Playwright |
| Package manager | npm |
| Hosting | (fill in) |

## Project facts (edit per project)
- Product and users:
- Brand or design system:
- Commands: dev `npm run dev`, types `npx tsc --noEmit`, lint `npm run lint`, test `npm test`, build `npm run build`
- Source folders: `src/`, migrations `supabase/migrations/`

## How to work
- For every software request, start with the `product-build` skill and apply each skill that matches, without being asked.
- The stack above overrides technology named in a skill. Apply the skill's rule with this stack's equivalent. If a check script does not support the stack, say so instead of reporting a pass.
- If the repository contradicts this file, point it out before building.
- Never edit `.agents/`, `tools/ci/` or the workflow to make a check pass.
- Do not deploy, run production migrations, delete data or read secret files without approval.

## Done means
Checks, types, lint, tests and build were run and passed, or each one not run is named. Auth, payments, personal data, destructive migrations and infrastructure are flagged for human review.
