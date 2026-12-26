---
name: poc-planning
description: >-
  Scopes a minimal, isolated proof of concept to answer one concrete technical
  question. Use when designing a spike, feasibility test, or experiment before
  committing to a full implementation. Do not use to compare already-understood
  design trade-offs (use arch-decision).
---

# PoC Planning

A PoC answers **one uncertain question**. It is not a prototype, a first draft
of production code, or shared infrastructure.

## Checklist

1. **Question & exit criteria.** Write the single yes/no or measurable question
   the PoC must answer, plus what result counts as "go" vs. "stop".
2. **Isolate.** Test only the uncertain piece. Prefer a standalone script or
   sandbox over integrating into existing services or repos.
3. **Fake the rest.** Stub unrelated dependencies, use dummy data, and skip
   auth/polish/error-handling that does not affect the question.
4. **Time-box & bound risk.** Pick a short time budget and run in a safe,
   disposable environment (never production unless explicitly required).
5. **Cleanup plan.** Plan to keep only the findings and conclusion. Before
   deleting anything, list the files this PoC created and ask the user.

## Output

Return: the question, pass/fail criteria, minimal setup, what is explicitly
out of scope, time-box, and disposal plan.
