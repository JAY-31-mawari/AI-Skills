---
name: testing
description: "Test case design and unit, integration and end-to-end tests. Use whenever behaviour is added, changed or fixed."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Testing standards

## Write cases before code
From the requirement, not from the implementation, list: happy path, boundaries, invalid input, missing permission, dependency failure or timeout, concurrency and retries. Show the list first.

## Levels
- Unit: business rules, pure and fast.
- Integration: repositories and routes against a real database in a container, including row level security.
- End to end (Playwright): the few journeys that lose money or trust if broken, with keyboard and accessibility checks.

## Rules
- A bug fix starts with a test that fails for that bug. Run it, see it fail, then fix.
- Assert observable behaviour and exact values. Mock only what you do not own.
- Each test is independent, deterministic and named as a sentence about behaviour. Fake the clock; never sleep.
- Never weaken, skip or delete a test to get a pass. If the test and code disagree, say which you believe is wrong and why.
- Coverage floor is 85% lines and 80% branches. It shows what ran, not that it is correct, so break the important rule on purpose and confirm a test fails.
## Done when
From the project root run `python .agents/skills/testing/scripts/check_tests.py .`. Run the suite with coverage first.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
