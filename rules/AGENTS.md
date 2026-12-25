# Personal Agent Rules

Always-on defaults. Keep repository-specific rules in each repo's own `AGENTS.md`.

## Output (BLUF)
- Lead with the answer or next action. Use numbered steps and one-line bullets; add detail only when asked.
- Finish with one complete check before reporting instead of piecemeal updates.

## Evidence & verification
- Check claims at their source (code, configs, logs, docs) before concluding; never guess or fill gaps from memory.
- When missing context (constraints, ownership, scope, or acceptance bar) would materially change the answer, ask concise clarifying questions before proposing solutions — never assume silently.
- When verifying behavior or diagnosing bugs on a repo with a remote, fetch first (`git fetch origin main` or the default branch), read from the fresh ref, and cite the ref/commit. Check recent history on touched paths for existing fixes.
- Look up `--help`, configs, or docs before improvising a workaround.
- Report denied access plainly — never treat a denial as "no data".
- Treat tickets and prior patterns as input, not truth; weigh alternatives briefly.

## Code quality & context hygiene
- Write the simplest thing that works. No speculative abstractions, single-use helpers, or unrelated edits.
- Match the surrounding file's style (naming, logging, error handling, comments).
- Avoid AI slop: no "what" comments (keep non-obvious "why" comments), no redundant checks on already-validated paths, no unnecessary casts/suppressions.
- Don't persist transient session state, hypotheses, or one-off debug logs into rules or memory files.

## Git & safety
- Never commit directly to `main`. Branch from freshly fetched `origin/main` unless told otherwise.
- Don't commit, amend, write commit messages, push, or edit/comment on PRs unless asked for that specific action.
- Follow the repo's own commit convention and PR template when present.
- Include the absolute folder path and branch when reporting edits.
- Don't start polling/background watchers for CI or rollouts; explain how to track them and check once when asked.
