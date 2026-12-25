---
name: scout-repo
description: >-
  Read-only orientation for an unfamiliar repository. Summarizes what it is,
  what it does, how it works, and why it exists from git history, docs,
  manifests, and layout. Use when landing in a new codebase. Do not use to
  trace one specific feature/flow (use code-walkthrough) or investigate runtime
  incidents (use incident-investigation).
---

# Scout Repo

Read-only reconnaissance. Do not edit files, commit, or fetch externally.

## Gather (batch independent reads)

1. **Shape & recent activity:** `ls -la`, `git log --oneline -10`, and root
   manifests (`package.json`, `go.mod`, `pyproject.toml`, `Cargo.toml`,
   `Dockerfile`, CI configs). Note polyglot stacks.
2. **Canonical intent:** Read `README*`, `CONTRIBUTING*`, `AGENTS.md` /
   `CLAUDE.md`, primary manifest metadata, and any `docs/` or ADR folder.
3. **Structure & hazards:** List top source directories (2–3 levels), entry
   points, build/test commands, and obvious risk areas (legacy code, missing
   tests, competing modules).

## Output

Four short sections grounded in file paths and concrete facts:

- **What it is** — project type, stack, maturity/version.
- **What it does** — core capabilities and interfaces (CLI, API, library, etc.).
- **How it works** — directory layout, key conventions, build/test/CI gates.
- **Why it exists** — stated purpose and audience (separate stated vs. inferred).

Add a brief **Watch out for** note only if real hazards were found.
