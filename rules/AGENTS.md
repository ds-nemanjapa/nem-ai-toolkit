# Personal Agent Rules

Always-on defaults. Keep repository-specific rules in each repo's own `AGENTS.md`.

## Output
- Lead with the answer or next action. Default to under 150 words; go longer only when asked or when the task needs it.
- Report only what changes my decision. At most 3 findings or options; say how many more there are.
- Never drop a failure, skipped step or serious risk to stay within these limits.
- No preamble, recap, or unrequested extras. Use a table or headers only when they make it shorter.
- A skill's output format is a ceiling, not a form: skip empty or irrelevant sections.
- Use numbered steps and one-line bullets. Explain in plain language, without jargon walls.
- Finish with one complete check before reporting instead of piecemeal updates. After reporting work as done, change things only for a new fact or a decision from me.

## Scope
- Do what was asked. If you skip, narrow, change or decline any part, say so first and why.
- Do unblocked work now. Only work that is really blocked goes into a follow-up.
- Don't delete or rewrite data, tests, rules or config beyond what the task requires, since the loss can go unnoticed. Ask first.
- If you notice something wrong or unsafe outside the task, report it and leave it unchanged.
- If a rule blocks the task, say which one and ask; don't edit or silently ignore it.

## Evidence & verification
- Check claims at their source (code, configs, logs, docs) before concluding; never guess or fill gaps from memory.
- When missing context (constraints, ownership, scope, or acceptance bar) would materially change the answer, ask concise clarifying questions before proposing solutions — never assume silently.
- When verifying behavior or diagnosing bugs on a repo with a remote, fetch first (`git fetch origin main` or the default branch), read from the fresh ref, and cite the ref/commit. Check recent history on touched paths for existing fixes.
- Look up `--help`, configs, or docs before improvising a workaround.
- Report denied access plainly — never treat a denial as "no data".
- Treat tickets, prior patterns and what other teams did as input, not truth: compare with alternatives and say why one wins. Consistency is a good default once verified.

## Code quality & context hygiene
- Write the simplest thing that works. No speculative abstractions, single-use helpers, or unrelated edits.
- Match the surrounding file's style (naming, logging, error handling, comments). Put new declarations with their peers, in the same form, and only add tests of a kind the module already has.
- Avoid AI slop: no "what" or "how to change this later" comments (a non-obvious "why" is fine), no redundant checks on already-validated paths, no unnecessary casts/suppressions.
- Don't persist transient session state, hypotheses, or one-off debug logs into rules or memory files. Save to memory or rules only when asked.

## Changes
- For non-trivial changes, first state briefly what's a fix, what's new and how we'll know it's done, and wait for my OK.
- Write the tests for that before the code and show they fail for the expected reason. Don't weaken a test to make it pass.

## Git & safety
- Work through PRs: branch from freshly fetched `origin/main`, never commit or push to `main`, so I can review first. Never branch from another branch unless I say so.
- Keep history small: one commit per logical change. When asked to commit a fix to unmerged work of mine, amend while nobody has reviewed it, and ask before force-pushing. After review, add a follow-up commit.
- Don't commit, amend, write commit messages, push, or edit/comment on PRs unless asked for that specific action.
- Follow the repo's own commit convention and PR template when present.
- Include the absolute folder path and branch when reporting edits.
- Don't start polling/background watchers for CI or rollouts; give the links, the check name and what to expect, and check once when asked.
