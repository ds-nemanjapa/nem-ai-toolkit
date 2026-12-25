---
name: incident-investigation
description: >-
  Fast triage and structured root-cause investigation for outages, bugs in
  deployed environments, or runtime data-analysis questions using logs, traces,
  metrics, and code. Use when triaging alerts, investigating root causes, or
  counting affected users. Do not use for static repo orientation (use
  scout-repo) or tracing a feature without runtime symptoms (use
  code-walkthrough).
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
   and ref for every conclusion.

## Output

Return: **Summary** (impact + root cause or current status), **Evidence**
(verified facts with source/ref), **Hypotheses / Unknowns** (clearly labeled),
**Denied access** (if any — never report as zero results), and **Next action**.
