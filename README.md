# nem-ai-kit

A small personal plugin of workflow skills and working rules for **Claude Code**,
**Codex** and **Antigravity** (`agy`).

## Support status

| Tool | Skills | Rules (`rules/AGENTS.md`) | Install tested |
| :--- | :--- | :--- | :--- |
| Claude Code | Yes | One link | Yes (2.1.350) |
| Codex | Yes | One link | Yes (0.176.0) |
| Antigravity | Yes | One link | Yes |

## Install

### Claude Code

```bash
claude plugin marketplace add ds-nemanjapa/nem-ai-toolkit
claude plugin install nem-ai-kit@nem-marketplace
```

Restart Claude Code. Skills are namespaced, for example `/nem-ai-kit:epic-context`.

### Codex

```bash
codex plugin marketplace add ds-nemanjapa/nem-ai-toolkit
codex plugin add nem-ai-kit@nem-marketplace
```

Start a new session. Codex reads the marketplace from
`.claude-plugin/marketplace.json`.

### Antigravity

From a local clone:

```bash
git clone https://github.com/ds-nemanjapa/nem-ai-toolkit
agy plugin install ./nem-ai-toolkit
```

Start a new session and the skills should show up.

## Enable the rules (once per machine)

Installing the plugin does not load `rules/AGENTS.md` in Claude Code or Codex.
Link it from the copy Claude Code keeps of this marketplace, so no clone is
needed. `ln` fails if the target file already exists.

```bash
mkdir -p ~/.claude/rules ~/.codex ~/.gemini
ln -s ~/.claude/plugins/marketplaces/nem-marketplace/rules/AGENTS.md ~/.claude/rules/nem-shared.md
ln -s ~/.claude/plugins/marketplaces/nem-marketplace/rules/AGENTS.md ~/.codex/AGENTS.md
ln -s ~/.claude/plugins/marketplaces/nem-marketplace/rules/AGENTS.md ~/.gemini/AGENTS.md
```

To get changes automatically, turn on auto-update for `nem-marketplace` in
Claude Code: `/plugin`, then **Marketplaces**.

## Hooks (Claude Code)

`memory-guard.py` asks you before Claude writes an auto-memory file. Writes made
through shell commands are not covered.

`clean-worktrees.py` runs at session start and removes worktrees of the current
repo, with their local branches, when your PR merged over 24 hours ago. It keeps
a worktree that is locked, in use by a process, contains another worktree, or has
uncommitted files or commits missing from the PR. Git-ignored files are deleted with the worktree.
It needs `gh` and `lsof`. The next session start reports what was removed, and
`~/.cache/nem-ai-kit/worktrees.log` keeps each branch and commit.

```bash
# List what would be removed
python3 hooks/clean-worktrees.py --dry-run <repo>

# Run the tests
python3 -m unittest discover -s tests
```

## Update

```bash
# Claude Code
claude plugin marketplace update nem-marketplace
claude plugin update nem-ai-kit@nem-marketplace

# Codex
codex plugin marketplace upgrade nem-marketplace
codex plugin add nem-ai-kit@nem-marketplace
```

## Uninstall

```bash
# Claude Code
claude plugin uninstall nem-ai-kit@nem-marketplace
claude plugin marketplace remove nem-marketplace

# Codex
codex plugin remove nem-ai-kit@nem-marketplace
codex plugin marketplace remove nem-marketplace
```

Also remove the three links above.

## Skills

| Question / task | Skill |
| :--- | :--- |
| "Why is prod broken? Triage this alert. How many users are affected?" | `incident-investigation` |
| "Plan this epic" or "start the next story" | `epic-context` |
| "Would these tests catch a broken change?" | `mutation-challenger` |

`mutation-challenger` is adapted from [inanna-malick/agent-skills](https://github.com/inanna-malick/agent-skills) under the MIT license in its folder.

## Structure

```text
nem-ai-toolkit/
├── plugin.json              # Antigravity manifest
├── .claude-plugin/
│   ├── plugin.json          # Claude Code manifest
│   └── marketplace.json     # Marketplace catalog (Claude Code and Codex)
├── rules/
│   └── AGENTS.md            # Short always-on principles
└── skills/<name>/SKILL.md   # One folder per skill
```

## Contributing to this repo

| Put in `rules/AGENTS.md` | Put in `skills/<name>/SKILL.md` |
| :--- | :--- |
| Always-on habits (answer first, YAGNI, verify at source, git safety) | Repeatable multi-step workflows and checklists |
| 1–2 lines per rule, since it loads every session | Loaded only when needed |

- Use only `name` and `description` in frontmatter.
- Each `description` says what the skill does, when to use it, and when not to.
- Analysis skills state that they are read-only.
- Every skill ends with an **Output** section.
- Keep `SKILL.md` short (about 25–45 lines). Move bulk into `references/` or
  `scripts/`.
- One skill owns each fact. Others name it as `plugin:skill` and don't copy it.
- Point to a skill's own files with `${CLAUDE_SKILL_DIR}`.
- Keep dates, commit hashes and one-off measurements out of skills.
- Keep company-specific URLs, infrastructure, emails and workflows out.
- Write instructions to the agent in the imperative. The owner is "I/me" in `rules/` and "the user" in skills.
- One bullet is one instruction with its condition. Give a reason only if it changes what the agent does.
- Spell out commands and flags only in a skill that documents that tool.
- Bump `version` in both `plugin.json` files with every change you release.
