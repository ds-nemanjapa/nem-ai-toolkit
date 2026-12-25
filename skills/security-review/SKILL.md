---
name: security-review
description: >-
  Read-only security audit of code, diffs, configs, or dependencies focused on
  real exploitability and trust boundaries. Use for security checks, auth/authz
  reviews, secret-leak checks, or pre-release risk audits. Do not use for
  general test audits (use test-quality-review).
---

# Security Review

Read-only audit. Report only concrete, evidence-backed findings — no generic
checkbox filler or theoretical noise without a reachable path.

## Check in scope

1. **Trust boundaries & auth** — Missing/bypassable authn or authz checks,
   privilege escalation, broken tenant isolation, unsafe session/token handling.
2. **Input & injection** — SQL/NoSQL, shell/command, template, XSS, SSRF, path
   traversal, unsafe deserialization, and unchecked redirects.
3. **Secrets & data exposure** — Hardcoded credentials, tokens/PII written to
   logs or error responses, overly broad CORS/headers, unencrypted storage.
4. **Defaults & dependencies** — Weak crypto/RNG, disabled TLS verification,
   permissive IAM/RBAC, known-risky or unpinned packages/actions.
5. **Abuse & resilience** — Missing rate limits, unbounded uploads/queries, or
   fail-open error paths on sensitive actions.

## Output

Return findings ordered by severity (**critical / high / medium / low**). For
each finding give: `path:line`, the concrete attack/failure scenario, evidence,
and the minimal fix. Note any areas that could not be verified (e.g., runtime
IAM, external WAF/config).
