# nem-ai-kit

Lean, tool-agnostic personal plugin for **Antigravity**, **Claude Code**, and
**Codex**. Designed to sit alongside company- or repo-specific plugins with zero naming collisions.

## Structure

```text
nem-ai-kit/
├── plugin.json                  # Antigravity / generic Agent Plugin manifest
├── .claude-plugin/
│   ├── plugin.json              # Claude Code plugin manifest
│   └── marketplace.json         # Claude Code marketplace catalog (git installs)
├── rules/
│   └── AGENTS.md                # Lean always-on principles (~27 lines)
└── skills/
    ├── arch-decision/           # Architecture options & trade-off analysis
    ├── code-walkthrough/        # End-to-end trace of one feature/flow/diff
    ├── incident-investigation/  # Fast triage + runtime/data root-cause RCA
    ├── poc-planning/            # Minimal isolated PoC scoping & cleanup
    ├── scout-repo/              # Read-only whole-repo orientation
    ├── security-review/         # Evidence-backed security audit
    └── test-quality-review/     # Test value & anti-pattern audit
```

## Skill Boundaries (Zero Overlap)

| Question / Task | Skill |
| :--- | :--- |
| "What is this repo?" | `scout-repo` |
| "How does this feature / PR / flow work?" | `code-walkthrough` |
| "Why is prod broken / triage this alert / count impact?" | `incident-investigation` |
| "Which design option should we pick?" | `arch-decision` |
| "How do we cheaply test this one unknown?" | `poc-planning` |
| "Are there real security risks in this code/diff?" | `security-review` |
| "Are these tests actually catching bugs?" | `test-quality-review` |

## Design Principles (Rules vs. Skills)

| Put in `rules/AGENTS.md` | Put in `skills/<name>/SKILL.md` |
| :--- | :--- |
| Always-on habits (BLUF, YAGNI, verify at source, hygiene, git safety) | Repeatable multi-step workflows or read-only audit checklists |
| 1–2 lines per rule (loaded every turn) | Loaded only on demand via progressive disclosure |
| Never duplicate what a skill owns | Keep `SKILL.md` short (~25–45 lines); push bulk into `references/` or `scripts/` |

Authoring rules for this repo:
- Standard frontmatter only (`name`, `description`) — no tool-specific keys.
- Each `description` states **what** it does, **when** to use it, and **when not to use it** when adjacent to another skill.
- Analysis skills explicitly state **read-only** so agents don't edit prematurely.
- Every skill ends with a concrete **Output** contract.
- Keep company-specific URLs, infra, emails, and workflows out of this repo.

## Using Across Tools

### Antigravity

Register this local clone in `~/.gemini/config/plugins.json` (each entry
directory is scanned one level deep for plugin folders):

```json
{
  "entries": [
    {
      "path": "/path/to/repos",
      "include_only": ["nem-ai-kit"]
    }
  ]
}
```

Or install from a local directory or existing Claude Code install:

```bash
agy plugin install /path/to/nem-ai-kit
agy plugin import claude
```

### Claude Code

Validate locally:

```bash
claude plugin validate .
```

Install from Git once pushed:

```bash
/plugin marketplace add <owner>/nem-ai-kit
/plugin install nem-ai-kit@nem-marketplace
```

### Codex

Symlink or copy `skills/` into `~/.agents/skills/` (global) or
`.agents/skills/` (per project), and reference `rules/AGENTS.md` directly.
# nem-ai-kit
