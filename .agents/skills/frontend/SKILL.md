---
name: frontend
description: "React and TypeScript engineering: components, structure, routing, client state, rendering performance. Use when writing or changing any frontend code."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Frontend standards

## Work in this order
1. State who uses the screen, their one main task, and the data it needs.
2. Plan tokens, layout and all states (loading, empty, error, partial, success, disabled). Check the existing design system first and reuse it.
3. Build small components, then run the gate.

## Structure
- `src/features/<feature>/{components,hooks,api,types}` with a single `index.ts` as the public surface. Shared primitives live in `src/ui/`.
- One component per file, named after the file. Under 250 lines.
- Server data goes through one data layer (TanStack Query or the project's equivalent). Derive values during render instead of syncing them into state.
- No `any`. Validate API responses at the boundary (for example with Zod).


## State ownership
| State | Lives in |
|---|---|
| Server data | the query cache, never copied into another store |
| Filters, tabs, page | the URL |
| Form fields | the form |
| Local UI | the component |
| Shared client state (cart draft, theme) | a small store such as Zustand, read with selectors |

## Code
- Comments explain why only. No `any`. Validate external data at the boundary.
- `setTimeout` only for real passage of time, with `// timer-reason:` above and cleanup.
- Error boundary at app and route level. Lazy-load routes, and copy `assets/chunk-reload.ts` (Vite) so open tabs survive a deploy.
- Virtualise long lists; measure before memoising.

## Done when
From the project root run `python .agents/skills/frontend/scripts/check_frontend.py src`. Run `tsc --noEmit`, lint and build.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
