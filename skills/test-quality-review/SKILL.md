---
name: test-quality-review
description: >-
  Read-only audit of tests in a diff, PR, or directory for real behavioral
  value, edge-case coverage, and coverage-padding anti-patterns. Use when
  reviewing test effectiveness or auditing weak/flaky tests. Do not use for
  security vulnerability audits.
---

# Test Quality Review

Read-only audit. Focus on whether each test would **catch a real bug** if the
behavior broke.

## Check every test file for

1. **Meaningful assertions** — Checks observable outputs, state changes, or
   specific error behavior (not just "didn't error" or no assertion at all).
2. **Behavior over internals** — Survives internal refactors. Flag heavy mock
   wiring that asserts call order/counts when the side effect isn't the contract.
3. **Isolation & determinism** — Independent of run order, cleans up resources,
   and avoids arbitrary sleeps for synchronization.
4. **Key edge cases** — Empty/zero/null inputs, boundary values, error paths,
   and concurrency/timeout cases where relevant.

## Anti-patterns to flag

- **Empty or tautological tests** (e.g., asserting a constant or a mock's own
  return value with no real logic exercised).
- **Call-without-assert** (invokes code solely for line coverage).
- **Copy-pasted cases** with no meaningful input/behavior variation.
- **Unreviewed snapshots/golden files** masking broken output.

## Do not flag

- Intentional smoke tests whose contract is simply "does not panic/error".
- Style/formatting preferences or missing tests for trivial getters/boilerplate.
- Interaction assertions when the side effect *is* the contract (e.g., emits
  an event).

## Output

Report findings ordered by severity (**high**: hides real bugs / false pass;
**medium**: brittle or missing key edge case; **low**: clarity/duplication)
with `path:line`, why it's weak, and the concrete fix. List every **high**
finding, even if that exceeds a general findings limit.
