---
name: pixelite-session
description: Open or close a work session on a project. Use when the user asks where we left off or what is next ("na czym stanęliśmy?", "co dalej?"), and when they end the day ("stop", "koniec na dziś", "zapisz progress", "do jutra").
argument-hint: "[start|stop]"
---

# Session

The repo's own session rules (`AGENTS.md`, "Session protocol" or similar) come first.

Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. The progress file is in English.

## Start

1. Read `PROGRESS.md` (or the file the repo uses), `git status -sb`, the last commits and open PRs (`gh pr list`).
2. Answer in at most 5 lines: where we stopped, what is unfinished (uncommitted files, open PRs), the next step.
3. Where the notes and git disagree, trust git and say so.
4. Ask whether to continue with that step. Change nothing.

## Stop

1. Update the progress file. No file yet: ask before creating one, and warn if the repo is public.
2. The "now" section is overwritten: at most 20 lines, current state and one next step first.
3. The log gets one new entry on top: date and up to 5 bullets (done, decided, not checked).
4. When shortening an old "now" section, move facts that still matter into the log. Do not drop them.
5. Report uncommitted files and open PRs. Do not commit or push unless asked.
