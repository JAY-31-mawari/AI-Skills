# Frontend failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Blank screen after a deploy (chunk load error) | Reload once on preload error; keep old assets; do not cache HTML | Delete a chunk in a preview build and navigate |
| One broken widget blanks the app | Route and widget error boundaries | Throw inside the component |
| Stale values from effects | Complete dependencies; derive during render | Hooks lint rule |
| Memory leak or duplicate listeners | Return cleanup from every subscription and timer | Mount and unmount repeatedly |
| Old user's data after logout | Clear query cache and stores on auth change | Log out, log in as another user |
| Typed input lost on error | Keep form state until success | Force a failed submit |
