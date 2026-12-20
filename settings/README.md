# Settings

Reusable `settings.json` fragments: permission allowlists, hooks, env. Never put secrets or machine-specific paths here (those go in `settings.local.json`, which is git-ignored).

## Hooks

- `hooks.json`: hook registration to merge into `~/.claude/settings.json` (or a project `.claude/settings.json`).
- `hooks/<name>.sh`: the scripts it calls. Copy them to `~/.claude/hooks/` and keep them executable. Needs `jq`.

| Hook | Event | What it does |
| --- | --- | --- |
| `block-main-push.sh` | `PreToolUse` on `Bash` | Blocks `git push` that names `main` / `master`, or names no branch while `main` / `master` is checked out. Exit 2 tells Claude to push a feature branch instead. |
