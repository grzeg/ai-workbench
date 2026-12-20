# Skills

One folder per skill: `skills/<name>/SKILL.md`.

```markdown
---
name: <short-kebab-case-name>
description: <when to use it: one sentence the agent matches against>
---

<instructions>
```

Add a skill when you reach for the same procedure a second time.

## Install with npx

The [`skills`](https://github.com/vercel-labs/skills) CLI installs from the `main` branch on GitHub. Replace `<name>` with the skill folder name:

```bash
# install for Claude Code in all projects
npx skills add grzeg/ai-workbench --skill <name> -g -a claude-code

# get the latest version
npx skills update <name> -g

# remove
npx skills remove <name> -g
```
