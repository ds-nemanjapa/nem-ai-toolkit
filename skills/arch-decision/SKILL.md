---
name: arch-decision
description: >-
  Read-only architecture analysis and trade-off evaluation comparing concrete
  design options against stated constraints. Use when choosing between designs,
  evaluating migrations, or drafting an ADR/RFC recommendation. Do not use for
  hands-on spike scoping (use poc-planning).
---

# Architecture Decision

Read-only analysis. Ground every constraint and dependency in actual code,
configs, or docs — do not guess system behavior.

## Steps

1. **Frame the decision.** State the problem, hard constraints (scale, latency,
   security, compliance, team capacity), and what is explicitly out of scope.
2. **List 2–3 viable options.** Always include the simplest viable option (or
   "do nothing / keep current design") alongside stronger alternatives.
3. **Compare on what matters.** For each option evaluate complexity, failure
   modes, operational burden, coupling, and migration/reversibility cost.
4. **Recommend clearly.** Pick one option, explain why it beats the runner-up,
   and list the concrete risks plus how to validate or reverse the choice.
   Call out any unknown that warrants a focused spike (handoff to
   `poc-planning`).

## Output

- **Context & constraints** — concise bullets.
- **Options** — compact comparison table (Option | Pros | Cons | Reversibility).
- **Recommendation** — choice, rationale, accepted trade-offs, and a 3–5 step
  sketch of how it works end-to-end.
- **Open risks / next step** — concrete checks or spike if needed.
