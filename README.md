<p align="center">
  <img src="assets/workbench.jpeg" alt="Cyberpunk workshop: a workbench with tools, a soldering iron and a holographic blueprint under neon light" width="100%">
</p>

<h1 align="center">ai-workbench</h1>

<p align="center">
  <em>Sharpen the tools. Then build.</em><br>
  My personal AI toolkit: skills, agents, settings, templates, notes.
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-00e5ff?style=flat-square">
  <img alt="Made for Claude Code" src="https://img.shields.io/badge/made%20for-Claude%20Code-ff2d6f?style=flat-square">
  <img alt="Status: work in progress" src="https://img.shields.io/badge/status-under%20construction-8a2be2?style=flat-square">
</p>

---

My workbench for AI work: the place I come back to before a project, pick the tools I need and get building.

## Toolbox

| Folder | What lives there |
| --- | --- |
| [`skills/`](skills) | Reusable procedures (`skills/<name>/SKILL.md`) |
| [`agents/`](agents) | Subagent definitions |
| [`commands/`](commands) | Slash commands |
| [`settings/`](settings) | `settings.json` fragments: permissions, hooks, env |
| [`templates/`](templates) | `AGENTS.md` / `CLAUDE.md` to copy into new repos |
| [`notes/`](notes) | Dated experiments: models, costs, what worked |

## Using it

Copy what you need into a project, or link a folder into `~/.claude/` so this repo stays the single source of truth.

```bash
# new project: start from the templates
cp templates/AGENTS.md templates/CLAUDE.md /path/to/project/

# global skill: symlink instead of copying
ln -s "$PWD/skills/<name>" ~/.claude/skills/<name>

# or install it from GitHub, no clone needed
npx skills add grzeg/ai-workbench --skill pixelite-shape -g -a claude-code
```

Use one of the two per skill. More `npx` commands: [`skills/README.md`](skills/README.md#install-with-npx).

## Skills

| Skill | Use it to |
| --- | --- |
| `pixelite-shape` | Turn an idea file into `docs/shape-notes.md` |
| `pixelite-prd` | Turn the notes into `docs/prd.md` |
| `pixelite-tech-stack` | Choose the stack and conventions: `docs/tech-stack.md` |
| `pixelite-design` | Decide modules, data model, contracts, access rules and environments: `docs/design.md` |
| `pixelite-roadmap` | Split the MVP into slices: `docs/roadmap.md` |
| `pixelite-build` | Build one slice of the roadmap |
| `pixelite-write-tests` | Add tests in the project's own style |
| `pixelite-new-component` | Add a UI component following the project's pattern |
| `pixelite-pr-review` | Review a PR or diff, comment on GitHub, fix the simple findings, summarize in the terminal |
| `pixelite-git-conventions` | Name branches, write commits, open PRs with a proper title and description |
| `pixelite-ship` | Commit, push, open a PR, wait for CI and merge (`/pixelite-ship`) |
| `pixelite-session` | Say where we left off; save progress at the end of the day |

New project, in this order:

```text
/pixelite-shape idea.md
/pixelite-prd
/pixelite-tech-stack
/pixelite-design
/pixelite-roadmap
/pixelite-build S-1
```

Each step writes one file under `docs/` and stops. Then repeat `/pixelite-build S-2`, `S-3` and so on. Use `pixelite-write-tests`, `pixelite-new-component` and `pixelite-pr-review` whenever you need them.

Agents: `code-reviewer` (read-only diff review) and `docs-verifier` (checks library claims against Context7). Link them with `ln -s "$PWD/agents/<name>.md" ~/.claude/agents/<name>.md`.

Chat with the developer is in Polish. Files, code, comments, docs and commits are in English.

## Workbench rules

- Add an item only when it is needed a second time.
- No secrets, tokens or machine-specific paths. Local overrides live in git-ignored `*.local.*` files.
- Notes are dated; they age better than memory.

## License

[MIT](LICENSE)
