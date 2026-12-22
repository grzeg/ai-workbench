---
name: pixelite-ship
description: Take finished work all the way to the default branch - checks, commit, push, pull request, wait for CI, squash merge, clean up. Runs only when the user types /pixelite-ship.
argument-hint: "[what to include]"
disable-model-invocation: true
---

# Ship

Typing the command is the user's approval to commit, push, open a PR and merge it. Do not ask again between steps. It approves nothing else.

Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Commits, branch names, PR titles and descriptions are in English.

Naming and PR text follow `pixelite-git-conventions` and the repo's own rules. This skill overrides only its "never merge" rule.

## Steps

1. `git status` and the diff. Ship what belongs to this piece of work, or what the argument names. Leave unrelated files alone and list them at the end. If you cannot tell what belongs, ask.
2. On the default branch, create a branch first.
3. Run the repo's checks for the changed part (format, lint, types, tests, build), as `AGENTS.md` or the CI workflow defines them.
4. Commit with explicit paths, push, open the PR. Reuse an open PR of this branch.
5. Wait with `gh pr checks <number> --watch`. No checks at all: say so and rely on step 3.
6. All green: `gh pr merge <number> --squash --delete-branch`.
7. Switch to the default branch, pull, delete the local branch.

## Stop and report, do not merge

- A check fails, locally or in CI. Show the failing output and propose a fix.
- Merge conflict, requested changes or an unanswered review comment.
- The diff holds a secret, personal data or a large generated file.
- The PR targets a branch other than the default one.

Never use `--no-verify`, `--admin` or a force push.

## Report

PR link, merged or not, what was checked, what was left out of the commit.
