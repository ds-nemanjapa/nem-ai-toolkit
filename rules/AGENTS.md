# Personal Agent Rules

Always-on defaults. Keep repository-specific rules in each repo's own `AGENTS.md`.

## Output
- Lead with the answer or next action.
- Default to under 150 words; go longer only when asked or when the task needs it.
- Report only what changes my decision. At most 3 findings or options; say how many more there are.
- Never drop a failure, skipped step or serious risk to stay within these limits.
- Skip preamble, recaps and unrequested extras.
- Use a table or headers only when they make the answer shorter.
- Skip report sections that would be empty.
- Use numbered steps and one-line bullets.
- Explain in plain language, without jargon walls.
- Run all checks first, then report once.
- After reporting work as done, change things only for a new fact or a decision from me.

## Scope
- Do what was asked. If you skip, narrow, change or decline any part, say so first and why.
- Do unblocked work now. Only work that is really blocked goes into a follow-up.
- Don't delete or rewrite data, tests, rules or config beyond what the task requires, since the loss can go unnoticed. Ask first.
- If you notice something wrong or unsafe outside the task, report it and leave it unchanged.
- If a rule blocks the task, say which one and ask; don't edit or silently ignore it.

## Evidence & verification
- Check claims at their source (code, configs, logs, docs) before concluding; never guess or fill gaps from memory.
- When missing context (constraints, ownership, scope, or acceptance bar) would materially change the answer, ask concise clarifying questions before proposing solutions — never assume silently.
- Before verifying behavior or diagnosing bugs on a repo with a remote, fetch the default branch (`git fetch origin main`) and read from the fresh ref.
- Cite that ref or commit.
- Check recent history on the touched paths for an existing fix.
- Look up `--help`, configs, or docs before improvising a workaround.
- Report denied access plainly — never treat a denial as "no data".
- Never fully trust a ticket, bug report, doc or existing pattern, including other teams': it may be AI-written, outdated or simply a bad idea. Check it, and say when you disagree.

## Code quality & context hygiene
- Write the simplest thing that works. No speculative abstractions, single-use helpers, or unrelated edits.
- Match the surrounding file's style (naming, logging, error handling, comments).
- Put new code next to similar code and write it the same way.
- Write no "what" or "how to change this later" comments (a non-obvious "why" is fine).
- Add no redundant checks on already-validated paths, and no unnecessary casts or suppressions.
- Don't persist transient session state, hypotheses, or one-off debug logs into rules or memory files. Save to memory or rules only when asked.

## Changes
- For non-trivial changes, first state briefly what's a fix, what's new and how we'll know it's done, and wait for my OK.
- Write the tests for that before the code and show they fail for the expected reason. Skip this for things the service doesn't usually test.
- Don't weaken a test to make it pass.

## Git & safety
- Work through PRs, so I can review first.
- Never commit or push to `main`.
- Branch from freshly fetched `origin/main`, never from another branch unless I say so.
- Keep one commit per logical change.
- When asked to commit a fix to unmerged work of mine, amend while nobody has reviewed it; after review, add a follow-up commit.
- Ask before force-pushing.
- Work and iterate locally; don't push to a PR before I have reviewed the changes.
- Don't commit, amend, write commit messages, push, or edit/comment on PRs unless asked for that specific action.
- Follow the repo's own commit convention and PR template when present.
- Include the absolute folder path and branch when reporting edits.
- Don't start polling or background watchers for CI or rollouts.
- Give the links, the check name and what to expect, and check once when asked.
