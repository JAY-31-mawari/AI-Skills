---
name: data-fetching
description: "Server state with TanStack Query: caching, fewer API calls, mutations, optimistic updates, loading and error states. Use whenever the UI reads or writes server data."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Data fetching

Use the project's data library; default to TanStack Query. Copy and adapt the files in `assets/`.

## Fewer calls
- One `queryClient` for the app, one query key factory per feature, one typed API client.
- Set `staleTime` by how fast the data really changes (reference data: minutes; prices or stock: seconds). The default of 0 refetches constantly.
- Same key means one shared request, so call the hook where the data is needed instead of passing it down.
- Debounce search input and pass the query's `signal` so abandoned requests are cancelled.
- Fix waterfalls and per-row requests with parallel queries or a batch endpoint.
- Paginate, keep previous page data as placeholder, prefetch on intent.
- After a write, update or invalidate only the affected keys.

## Writes
- Disable the control while pending, and send one idempotency key per user intent, reused on retry.
- Optimistic updates only when failure is rare and reversible: cancel, snapshot, apply, roll back on error, invalidate when settled. Never for payments or stock reservation.
- Do not retry writes automatically.

## Every view
Handle pending, error with retry, empty, success and background refetch. `assets/QueryView.tsx` does this.

## Done when
From the project root run `python .agents/skills/data-fetching/scripts/check_data.py src`. Load the screen with the network panel open: no duplicate or per-row requests, and list the request count before and after.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
