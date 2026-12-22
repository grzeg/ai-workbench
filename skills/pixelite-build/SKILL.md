---
name: pixelite-build
description: Build one slice from docs/roadmap.md: plan its tasks, implement them on a branch with the project's conventions, verify every "Done when" check and update the roadmap.
argument-hint: "[S-number, for example S-2]"
disable-model-invocation: true
---

# Build

Build one slice of the roadmap, and nothing more. The roadmap says what the slice must do. This skill plans the tasks, writes the code, proves the slice works and records the result.

Slice: $ARGUMENTS (default when empty: the first slice with status `todo` whose dependencies are all `done` and that nothing blocks)

## Rules

- Build only what the slice covers. Do not add features, do not touch non-goals, and do not start the next slice.
- The slice, the PRD and the tech stack decide. Never fill a gap yourself: every behavior, number and rule comes from the PRD, the roadmap, the tech stack or an answer from the user. The rest is a question.
- Follow the Conventions in `AGENTS.md`: branch names, commits, pull requests, code and language. If the conventions are missing, say so and ask whether to settle them with `/pixelite-tech-stack` first.
- No new dependency or tool outside the tech stack without asking. When there is more than one reasonable approach to a task, stop and ask with your recommendation.
- Never push, deploy or put anything online without the user's approval for that step. Never commit secrets or machine-specific paths.
- Write only code, tests and docs for the slice, plus the status and checkboxes of this slice in `docs/roadmap.md`. Leave the PRD and the tech stack as they are. Tasks live in the chat, not in a file.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Code, comments, docs, commits and pull requests are in English. Text the product shows to its users stays in the product's language.

## 1. Read the inputs

- `docs/roadmap.md`, `docs/prd.md`, `docs/tech-stack.md` or `docs/design.md` is missing: say which, suggest `/pixelite-roadmap`, `/pixelite-prd`, `/pixelite-tech-stack` or `/pixelite-design`, and stop.
- Read `AGENTS.md` for the commands, conventions and suggested skills.
- Read the DS decisions of the slice in `docs/design.md`: the entities, contracts, access rules and environments it uses.
- The slice does not exist, is already `done`, depends on a slice that is not `done`, or is blocked by an open question (Q, TQ, RQ): say what, and ask whether to settle it first or pick another slice. Do not build around it.
- The working tree has uncommitted changes that are not yours: say so and ask before you create a branch.
- For every FR, NFR and BR the slice covers, read its text and acceptance criteria in the PRD. Read the Tests convention in `AGENTS.md` to learn how each NFR is measured. The slice's Done when is the target.

## 2. Plan the tasks

Split the slice into tasks. A task is small enough to build, check and commit on its own, and it ends with something you can run or test. Order them so that the thinnest path through the slice works first.

Show the plan in one message: the tasks in order, the files or areas each one touches, and how each is checked. Name any decision you need from the user. Wait for the user to confirm or change it.

## 3. Branch

Create a branch from the default branch, named by the convention in `AGENTS.md`. Branch names are your decision, no question needed. If the convention is missing, use `<type>/<short-description>`.

## 4. Build task by task

For each task:

1. Write the code that the task needs, in the style of the surrounding code. For logic and rules, write the test first or together with the code. If the `pixelite-write-tests` skill is available, use it. If the task is a UI component and the `pixelite-new-component` skill is available, use it.
2. When you use a library API you are not sure about, check its current documentation first (the `context7-mcp` skill, if available).
3. Run the checks from `AGENTS.md` that are cheap: format, lint, types and the tests for the changed code. Fix failures before you go on. If a check fails and you cannot fix it, say so instead of hiding it.
4. Commit the task by the commit convention. Ask once, before the first commit, whether you may commit on this branch, and remember the answer.

Build to the design: the entity fields, contract shapes, access checks and configuration names come from `docs/design.md`. Add only the migration for the entities this slice uses, and keep secrets out of the repository. If the design does not fit what the code needs, do not adapt it silently.

If a task shows that the roadmap, the PRD or the design is wrong or incomplete, stop and tell the user which file needs which change, and suggest the skill that updates it. Do not edit it yourself.

## 5. Verify the slice

Go through every line of Done when, and every acceptance criterion of every FR and NFR the slice covers:

- Run it, test it or look at it, and write down the evidence: the command and its result, or what you saw.
- For UI, start the app and check the flow, including the loading, empty and error state of each screen. If you cannot (no browser, no access), say so and mark the criterion as not verified.
- For every NFR the slice covers, measure it the way the tech stack says and record the number next to the target: the performance result and the conditions, the browsers and devices it ran on, the accessibility check result. A browser or device you could not run is not verified. Do not claim a target is met from reading the code.
- Run the full set of checks from `AGENTS.md`: format, lint, types, tests and build.

A criterion that fails or is not verified stays unchecked. Do not mark a slice `done` with an unchecked line.

## 6. Review

Use the suggested skills from `AGENTS.md` if they are available. By default: `/simplify` on the change, `/code-review` before the pull request, and `/security-review` when the slice touches login, permissions, payments, files, user input or secrets. Fix what is real. Tell the user what you skipped and why.

## 7. Record and finish

- In `docs/roadmap.md`, set the slice status (`in progress` while something is open, `done` only when every line is checked) and tick the checked boxes.
- Show the user: the branch, the commits, the evidence for each Done when line, what is not verified, and anything you decided that the user might not expect.
- Offer to push the branch and open a pull request. The title follows the convention in `AGENTS.md`, and the description follows its template. Do it only after the user agrees.
- Name the next slice that can start, and stop. Do not start it.
