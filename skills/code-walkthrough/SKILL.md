---
name: code-walkthrough
description: >-
  Read-only end-to-end trace of a single feature, request path, module, or diff
  with exact file:line citations, data flow, and gotchas. Use when asked how a
  specific piece of code works or to explain a PR/change. Do not use for
  whole-repo orientation (use scout-repo) or runtime outages (use
  incident-investigation).
---

# Code Walkthrough

Read-only analysis. Do not edit files or run mutating commands.

## Steps

1. **Pin the scope.** Confirm the entry point (route, CLI command, handler,
   symbol, or diff range) and follow only the code path relevant to it.
2. **Trace end-to-end.** Walk from entry point through validation, business
   logic, external calls/persistence, error paths, and output/side effects.
   Read actual implementations — never infer behavior from names alone.
3. **Note boundaries & invariants.** Call out key assumptions, feature flags,
   transactions, retries, auth checks, and non-obvious failure modes.
4. **Stay grounded.** Cite `path:line` for every claim. If a branch depends on
   runtime config or external systems you cannot see, state that plainly.

## Output

- **Overview** — 2–3 sentences summarizing what the flow does.
- **Flow** — numbered steps from entry to exit with `path:line` links.
- **Key invariants & gotchas** — short bullets for edge cases, coupling, or
  surprising behavior (omit if none).
- **Unverified edges** — anything external or dynamic not visible in code.
