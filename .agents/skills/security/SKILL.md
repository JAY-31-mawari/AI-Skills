---
name: security
description: "Security review of input, authentication, authorisation, secrets, dependencies and LLM features. Use on every change that touches them, even if security was not mentioned."
---

Stack: follow `AGENTS.md`. TypeScript and React examples are defaults.

# Security standards

## Method
1. List entry points, who can call each, and what data they reach.
2. For each, ask: who is this, are they allowed to touch this specific record, and what if the input is hostile?
3. Report findings as severity, file and line, how it is exploited, and the fix.

## Required
- Authorisation on the server for every request, checked against the record owner. Deny by default.
- Schema validation with size limits; parameterised queries; output encoding; sanitise any HTML.
- Secrets from a secret manager or environment, never in code, logs or client bundles.
- Sessions in `HttpOnly`, `Secure`, `SameSite` cookies; verify token signature, issuer, audience and expiry; CSRF protection for cookie auth.
- Passwords hashed with argon2id or bcrypt, or delegated to the identity provider.
- Rate limits on login and expensive routes; security headers; CORS allow list.
- Server-side URL fetches use an allow list (SSRF). Uploads are checked by content and size and stored outside the web root.
- New dependencies need a reason, a pinned lockfile and a clean audit.

## LLM features
Treat model input from users and documents, and all model output, as untrusted. Enforce permissions in code, not in the prompt. Validate output before using it in queries, HTML or actions. Cap tokens and cost.

A critical or high finding means the gate is FAILED.
## Done when
From the project root run `python .agents/skills/security/scripts/check_security.py .`. Run dependency, secret and static scans where available.
Walk `references/failures.md` and, for each row that applies to this change, give the proof. Fix findings instead of editing checks or thresholds. Report what you could not run as not verified.
