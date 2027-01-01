---
name: incident-investigation
description: >-
  Triages and root-causes outages and bugs in deployed environments from logs, traces, metrics and code, read-only. Use when triaging alerts, investigating a root cause or counting affected users. Not for explaining code without runtime symptoms.
---

# Incident Investigation

Read-only unless asked to apply a fix.

## Steps

0. **Triage first (if urgent or uncategorized).** Identify what is broken,
   blast radius, severity, and whether an immediate mitigation/rollback is
   needed before going deep. Stop here if triage alone answers the request.
1. **Confirm access.** List which tools and environments this session can
   reach (observability, cloud CLI, DB, issue tracker) and flag gaps. Read any
   environment access rules before planning checks.
2. **Inventory sources before querying.** List candidate data sources (logs,
   traces, metrics, RUM, DB/warehouse, auth/IdP). Probe cheaply to see what
   each carries, then agree on sources and definitions with the user. Never
   defer with "not checked, worth checking later" — check now or ask.
3. **Verify from primary evidence.** Trace claims against live data and freshly
   fetched code (deployed commit SHA or `origin/main`). Cite the query/source
   and ref for every conclusion. For a root cause, show a working case next
   to the failing one, differing in one thing.

## Output

Return: **Summary** (impact + root cause or current status), **Evidence**
(verified facts with source/ref), **Hypotheses / Unknowns** (clearly labeled),
**Denied access** (if any — never report as zero results), and **Next action**.
