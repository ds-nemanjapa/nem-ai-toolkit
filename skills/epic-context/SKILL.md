---
name: epic-context
description: >-
  Plans an epic into stories or summarizes an existing one, and starts or finishes one story using a shared epic file. Use for multi-story work with shared context, not for single small changes.
---

# Epic Context

Share context through `docs/epics/<name>/EPIC.md`, not through long sessions.
Use another location if the user or repo prefers one.

## Steps

- **Plan an epic.** Read the relevant code, interview the user, then write
  `EPIC.md`. No code changes. Stop for review.
- **Adopt an existing epic.** When the stories already exist, read the epic,
  all its stories and the relevant code, then write `EPIC.md`, saying for each
  story what it contributes. Report gaps and conflicts between stories. Don't
  edit the epic or stories, or change code. Stop for review.
- **Start a story.** In a fresh session, read `EPIC.md` and the story, check
  that its dependencies are merged, and confirm assumptions against current
  code. Report mismatches.
- **Finish a story.** In the same PR, record new decisions, gotchas and status
  in `EPIC.md`. Ask before removing or reversing an existing entry.

## EPIC.md contents

Keep it short: goal, out of scope, decisions with reasons, contracts between
stories, conventions with example paths, gotchas, and stories with
dependencies and status. Mark each decision as verified, with `file:line`,
or assumed.

## Output

Return the epic plan, the story's done criteria, or what changed in `EPIC.md`.
