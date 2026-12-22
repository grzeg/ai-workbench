---
name: pixelite-git-conventions
description: Name branches, write commit messages and open pull requests with a proper title and description. Use when creating a branch, committing, pushing or opening or editing a PR, and when a repo has no git conventions yet and needs them set up.
---

# Git conventions

One routine for branches, commits and pull requests, so the history reads the same everywhere.

Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Branch names, commits, pull requests and convention files are in English.

## 1. Find the repo's own rules first

Read `CONTRIBUTING.md`, the git section of `AGENTS.md` and `.github/pull_request_template.md`. If they exist, follow them and ignore the defaults below. Check the hooks too (`lefthook.yml`, `.husky/`): they show what is enforced.

If nothing exists and the user wants conventions, go to "Set up a repo" at the end.

## 2. Branch

- Format: `<type>/<short-kebab-description>`. Lowercase letters, digits and hyphens, at most 50 characters.
- Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`, `perf`.
- Put the app or area into the description in a monorepo (`feat/tank-react-ecosystem`).
- Branch from an up-to-date default branch. One topic per branch. Never commit to the default branch.
- Do not keep generated names (`claude/...`, `patch-1`, `wip`). Rename with `git branch -m <new-name>`.

## 3. Commit

- Format: `<type>(<scope>): <subject>`, [Conventional Commits](https://www.conventionalcommits.org/). Scope is optional (one word, for example the app).
- Subject: English, imperative ("add", not "added"), lowercase start, no trailing period, at most 72 characters.
- Add a body only when the reason is not obvious from the diff. Say why, not what.
- Breaking change: `!` after the type or scope, plus a `BREAKING CHANGE:` line in the body.
- Stage explicit paths. Do not sweep unrelated local files (other work in progress) into the commit.
- Never skip hooks (`--no-verify`). If a hook rejects the message or branch, fix it.

## 4. Pull request

- Title: same format as a commit, `<type>(<scope>): <subject>`. Never leave the title that GitHub generates from the branch name.
- Description, always filled in:
  1. **What and why**: one or two sentences.
  2. **Changes**: short list.
  3. **How it was checked**: the commands run and what was looked at. Say what was NOT checked.
  4. **Notes for the reviewer**: risks, follow-ups, linked plan item. Drop the section when empty.
- One topic per PR. If the diff mixes unrelated changes, say so and suggest splitting.
- Prefer squash merge, so the PR title becomes the commit on the default branch.
- Push and open the PR only when the user has asked for that step. Never merge it yourself.

## 5. After merge

Delete the branch (remote and local) once its PR is merged. List what is left with `git branch -r --merged origin/<default>`, and check each branch has a merged PR before deleting, because a branch with unmerged commits is not stale.

## Set up a repo

Only on the user's request, as one PR of its own:

1. `CONTRIBUTING.md`: types and scopes, branch format, commit format, PR rules, hooks.
2. `.github/pull_request_template.md` with the four sections from step 4.
3. Hook scripts that check the commit message (`commit-msg`) and the branch name (`pre-push`). Use the repo's existing hook runner. Plain shell with `grep -E` is enough; no new dependency. Test each script on a good and a bad example, and run the real hook once.
4. A short pointer in `AGENTS.md` to `CONTRIBUTING.md`.
5. Suggest, but do not change without asking, the GitHub settings: squash merge only, and automatic deletion of merged branches.
