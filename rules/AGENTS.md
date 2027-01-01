# Personal Agent Rules

Always-on defaults. Keep repository-specific rules in each repo's own `AGENTS.md`.

## Output
- Lead with the answer or next action, in plain language.
- Default to under 150 words; go longer only when asked or when the task needs it.
- Skip preamble, recaps and unrequested extras.
- At most five findings; say if there are more.
- Never drop a failure, skipped step or serious risk.
- Run all checks first, then report once.
- After reporting work as done, change things only for a new fact or a decision from me.

## Scope
- Do what was asked. If you skip, narrow, change or decline any part, say so first and why.
- When I ask you to explain, diagnose, review or plan, don't change code unless I also ask for a fix.
- Do unblocked work now. Only work that is really blocked goes into a follow-up.
- Don't delete or rewrite data, tests, rules or config beyond what the task requires, since the loss can go unnoticed. Ask first.
- Make meaningful changes within the task. Mention unrelated or unsafe things in one line, leave them unchanged and don't chase them.
- After fixing a bug, search for the same mistake elsewhere and list what you find; don't fix it unasked.
- If a rule blocks the task, say which one and ask; don't edit or silently ignore it.
- When starting a session or subagent, give it a "done when" check and require the output as proof.

## Evidence & verification
- Check claims at their source (code, configs, logs, docs) before concluding; never guess or fill gaps from memory.
- Ask only if a wrong guess would change the result. Otherwise go ahead and say what you assumed.
- Before asking me a question, explain the problem in a few plain sentences, as if I read nothing above, and say what each answer leads to. Ask one question at a time.
- Start new work from fresh `origin/main`. Review a branch as it is. For deployed behaviour, read the deployed version. Say which commit you used.
- If a local tool is broken or outdated, fix my install (no temporary copies) and tell me. Ask first only if it needs sudo or could break another repo.
- Check recent history on the touched paths for an existing fix.
- Before reporting a bug, check that a real caller can reach it, or say you couldn't.
- Look up `--help`, configs, or docs before improvising a workaround.
- Report denied access plainly — never treat a denial as "no data".
- Never fully trust a ticket, bug report, doc or existing pattern, including other teams': it may be AI-written, outdated or simply a bad idea. Check it, and say when you disagree.

## Code quality & context hygiene
- Write the simplest thing that works. No speculative abstractions or single-use helpers.
- Match the surrounding file's style (naming, logging, error handling, comments).
- Put new code next to similar code and write it the same way.
- Write no "what" or "how to change this later" comments (a non-obvious "why" is fine).
- Add no redundant checks on already-validated paths, and no unnecessary casts or suppressions.
- Don't persist transient session state, hypotheses, or one-off debug logs into rules or memory files. Save to memory or rules only when asked.

## Changes
- Write the tests for a change before the code and show they fail for the expected reason.
- Don't add tests with no real value, such as for a one-line helper the service doesn't test: they add clutter and break easily.
- Test observable behaviour, not implementation details.
- Never delete, skip or weaken a test to make it pass.
- After changing code, run the affected tests before reporting it done, and show the output.
- For new or changed SQL, check the query plan on realistic data before reporting it done. For a changed query, compare it with the old plan.

## Git & safety
- Commit, push or touch a PR only when I ask. Push only after I've reviewed the diff and lint and tests pass.
- Before asking me to review a non-trivial code change, have a fresh agent that didn't write it run /code-review on it, fix what holds up and list what you didn't fix.
- Never commit or push to `main`: the platform rejects it, and changes go through reviewed PRs.
- Branch from freshly fetched `origin/main`, never from another branch unless I say so.
- Keep one commit per logical change.
- When asked to commit a fix to unmerged work of mine, amend while nobody has reviewed it. After review, prefer a new commit, so nothing looks changed behind their back.
- Force-push without asking only when the push was requested, the branch is my own PR branch and nobody has reviewed or commented on it. Use `--force-with-lease`. Otherwise ask.
- When you see that my PR has merged, offer to remove its worktree and local branch, but only if they hold no uncommitted changes or commits missing from the PR.
- Follow the repo's own commit convention and PR template when present.
- Include the absolute folder path when reporting edits.
- Don't watch or poll PRs, comments, CI or rollouts. Check once when I ask.
- Give me the links, the check name and what to expect.
