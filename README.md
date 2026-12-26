# nem-ai-kit

A small personal plugin of workflow skills and working rules for **Claude Code**,
**Codex** and **Antigravity** (`agy`).

## Support status

| Tool | Skills | Rules (`rules/AGENTS.md`) | Install tested |
| :--- | :--- | :--- | :--- |
| Claude Code | Yes | Manual step | Yes (2.1.350) |
| Codex | Yes | Manual step | Yes (0.176.0) |
| Antigravity | Yes | Expected to load automatically (not yet checked) | Yes |

## Install

### Claude Code

```bash
claude plugin marketplace add ds-nemanjapa/nem-ai-toolkit
claude plugin install nem-ai-kit@nem-marketplace
```

Restart Claude Code. Skills are namespaced, for example `/nem-ai-kit:arch-decision`.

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

## Enable the rules (Claude Code and Codex)

Installing the plugin does **not** load `rules/AGENTS.md` in these two tools.
Clone the repo, then run the commands below from the folder that contains the
clone.

**Claude Code:** import the file into your global memory. It stays in sync when
you `git pull`.

```bash
mkdir -p ~/.claude
printf '\n@%s\n' "$PWD/nem-ai-toolkit/rules/AGENTS.md" >> ~/.claude/CLAUDE.md
```

**Codex:** append a copy to your global instructions. Run this once, and replace
the copied section by hand when the rules change.

```bash
mkdir -p ~/.codex
cat nem-ai-toolkit/rules/AGENTS.md >> ~/.codex/AGENTS.md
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

Also remove any rules you added to `~/.claude/CLAUDE.md` or `~/.codex/AGENTS.md`.

## Skills

| Question / task | Skill |
| :--- | :--- |
| "Why is prod broken? Triage this alert. How many users are affected?" | `incident-investigation` |
| "Which design option should we pick?" | `arch-decision` |
| "How do we cheaply test this one unknown?" | `poc-planning` |
| "Are these tests actually catching bugs?" | `test-quality-review` |
| "Plan this epic" or "start the next story" | `epic-story` |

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
- Keep company-specific URLs, infrastructure, emails and workflows out.
- Bump `version` in both `plugin.json` files with every change you release.
