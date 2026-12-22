# Settings

Reusable `settings.json` fragments: permission allowlists, hooks, env. Never put secrets or machine-specific paths here (those go in `settings.local.json`, which is git-ignored).

## Hooks

- `hooks.json`: hook registration to merge into `~/.claude/settings.json` (or a project `.claude/settings.json`).
- `hooks/<name>.sh`: the scripts it calls. Copy them to `~/.claude/hooks/` and keep them executable. Needs `jq`.

| Hook | Event | What it does |
| --- | --- | --- |
| `block-main-push.sh` | `PreToolUse` on `Bash` | Blocks `git push` that names `main` / `master`, or names no branch while `main` / `master` is checked out. Exit 2 tells Claude to push a feature branch instead. |
| `require-review.py` | `PreToolUse` on `Bash` and MCP merge tools | Blocks a merge to `main` / `master` until the `pr-reviewer` subagent has posted a passing review of the PR head. A PR merge passes only as `gh pr merge <number> [flags]` on its own line; any other command that reads like a merge is blocked, quoted text included. Needs `gh` and Python 3. Copy the script again after changing it. Test: `python3 settings/hooks/test_require_review.py`. |

`require-review.py` is registered through [skillshare](https://github.com/runkids/skillshare), not `hooks.json`. From the repo root:

```bash
mkdir -p ~/.claude/hooks ~/.claude/agents
cp settings/hooks/require-review.py ~/.claude/hooks/   # copy, so a branch switch cannot remove it
ln -s "$PWD/agents/pr-reviewer.md" ~/.claude/agents/
skillshare hooks add require-review --file settings/skillshare/require-review.yaml --sync
```
