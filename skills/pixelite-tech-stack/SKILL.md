---
name: pixelite-tech-stack
description: Choose the tech stack for a new project from docs/prd.md, one decision at a time, and write docs/tech-stack.md with the reason and rejected alternative for each choice.
argument-hint: "[path-to-prd.md]"
disable-model-invocation: true
---

# Tech stack

Choose the smallest stack that meets the PRD and that the user can build and maintain. The result records each choice and why it was made. It is not an architecture, a data model, a roadmap or code.

PRD: $ARGUMENTS (default when empty: `docs/prd.md`)

## Rules

- Do not write code, scaffold, install packages or create accounts. The only file you write is `docs/tech-stack.md`. Leave the PRD as it is.
- Every choice answers a need: a requirement, business rule, constraint or risk from the PRD, or something the user told you. A layer that nothing needs is left out, not filled with a default.
- Prefer fewer parts, and tools the user already knows. A new tool has to earn its place, because the user pays for learning and running it.
- You recommend, the user decides. Record only choices the user confirmed.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Write the file in English, whatever the language of the PRD or the conversation. Text the product shows to its users, and quotes of it, stay in the product's language.

## 1. Read the PRD

- File not found: say so, suggest running `/pixelite-prd` first, and stop.
- PRD status is `Draft`: list the blocking questions, say which of them could change the stack, and ask whether to continue or settle them first.
- If `docs/tech-stack.md` already exists, read it and ask whether to update it or start over. Never overwrite it without that answer. When updating, keep existing TS numbers, give new choices the next free number and do not reuse removed ones.
- If the repository already contains an application, say what stack you found and ask whether it is fixed. A fixed choice goes into the file as a constraint and is not discussed again.

## 2. Find what drives the choice

List the PRD items that rule options in or out, with their numbers: the non-functional requirements (supported browsers and devices, performance targets such as Core Web Vitals, accessibility level, search visibility), the screens and the look and feel, accessibility, offline use, real-time updates, login and permissions, stored data and its sensitivity, files, payments, outside services, expected load. Leave out items that any stack would meet.

Then ask about what the PRD does not say and the choice depends on. One question per message, only those that matter here:

- which technologies the user knows well, and whether learning a new one is a goal of the project
- who builds and maintains it
- the monthly budget for hosting and services
- required or forbidden providers, and where data must be stored

"I don't know" is a valid answer. Record it as an open question and move on.

## 3. Decide, one layer per message

Go in this order, because later layers depend on earlier ones. Skip layers without a driver.

1. Platform (web, mobile, desktop, CLI) and rendering
2. Language and framework
3. Interface: styling and components. Skip it for a product with no screen. Go by the Interface section of the PRD constraints: the screens, the device, the look and feel, accessibility. Decide how it is styled and whether to use a component library or design system, and say whether the choice covers the form fields, tables, dialogs and navigation the screens need. Check that the library's components are accessible and how its code is added to the project (a package or copied files).
4. Data storage
5. Login and permissions
6. Outside services (payments, email, files, AI)
7. Hosting and deployment
8. Checks and conventions: types, lint, formatting, tests, CI, and how changes get in. Every project needs these, so that mistakes show up early. Also decide how each NFR gets checked, because a target nobody measures is not a requirement: the test levels (logic, components, whole flows in a real browser, accessibility), the browsers the tests run on, how performance is measured (lab tool in CI, real user data after launch) and what monitors errors after launch. Pick only what an NFR or a risk needs.

For each layer give your recommendation, the driver behind it, one realistic alternative, and what the user gives up by not taking it. Merge layers when one tool covers them.

Before you recommend a tool, check its current state in official documentation or the package registry, because your own knowledge may be out of date: the current stable version, whether it is maintained, whether it works with the choices already made, and its price or free tier limits when cost matters. Keep product details and personal data out of search queries. If you cannot check something, say so and mark it `unverified`.

For layer 8, after the tools, settle the conventions before any code exists. Propose them all in one message, so the user can accept them with one answer or change single lines:

- Branch names. Default: `<type>/<short-description>`, with the same types as commits.
- Commit messages. Default: Conventional Commits, subject in English, imperative mood, with the list of allowed types and whether a scope is used (`feat(auth):`) and which scopes.
- Pull requests. Default: the title follows the commit format, the description has a short template (what and why, how to test, screenshots when the UI changes), one concern per pull request, and the merge method (squash keeps the title as the commit).
- Code. Propose rules for what the formatter and linter cannot enforce: file and folder names, names of variables, functions, components and types, folder structure, import order, error handling, and where tests live and how they are named. Base them on the framework's own conventions.
- Tests. Which levels exist, what each one covers, the browsers and devices they run on, and the performance and accessibility checks that back the NFRs, with the budgets as numbers from the PRD.
- Dependency updates. Default: Dependabot version updates in `.github/dependabot.yml`, one entry for each package ecosystem the project uses, plus `github-actions` when workflows exist. Weekly schedule on one day. Minor and patch updates in one group per ecosystem, so there is one pull request a week. Major updates are not grouped: each gets its own pull request and a manual review of the changelog. `cooldown` delays new releases (default: 3 days for patch, 7 for minor, 30 for major), so a compromised release is caught before it arrives. Security updates are not delayed by it. `open-pull-requests-limit` of 3. `commit-message.prefix: chore` with `include: scope`, so the title is `chore(deps): ...` as Conventional Commits asks. GitHub Actions are pinned by commit SHA with the version in a comment. Merge when the required checks are green; never merge automatically, and read the changelog of every major update first. Check the option names against the Dependabot documentation before writing them down.
- Language. Default: code, comments, docs and commits in English; chat with the developer in Polish; the user interface language follows the PRD.
- Suggested skills. Name the skills that fit this project and say when to use each, so they are used from the first day. Default: `/pixelite-build <slice>` to build a roadmap slice, `/code-review` before opening a pull request, `/simplify` after a larger change, `/security-review` before merging anything that touches login, permissions, payments, files or user input, `context7-mcp` whenever code uses a library API, and `/caveman-commit` for commit messages if the user uses it. For a frontend project add `pixelite-write-tests`, `pixelite-new-component` and `pixelite-pr-review`. Leave out those the project has no use for, and skills that are not installed: say that they are missing and leave installing to the user.
- When each check runs. Default: the formatter on save; the formatter and the linter on changed files before a commit; the commit message check on commit; the type check before a push.
- Checks a pull request must pass before merge. Default: formatting, lint, types, tests and build.

Whatever the user confirms must be written to `AGENTS.md` as rules for agents, in the same words. Do not leave conventions only in this file. If the user has an `AGENTS.md` template (for example `templates/AGENTS.md` in their toolkit repository), use its sections as the structure. Otherwise use the Conventions section below.

Leave out what the stack has no use for. The tools that run hooks and check commit messages are choices like any other.

While deciding:

- When the user picks something that conflicts with a driver, say so once and name the requirement. The user decides, and the conflict goes to Risks.
- When a requirement makes the stack much more complex or expensive, say what it costs and what would be simpler without it. If the user wants to change the requirement, note it under PRD changes needed and suggest updating the PRD with `/pixelite-prd`. Do not change it yourself.
- If the user wants to stop, go to step 4 and list the undecided layers as open questions.

## 4. Write the file

Write `docs/tech-stack.md` from this template, creating `docs/` if needed. Write "None" in an empty section.

Status is `Draft` while an open question or a needed PRD change could alter a choice. Otherwise it is `Ready`.

```markdown
# Tech stack: <product name>

Status: <Draft | Ready>

Source: <path to the PRD>

Date: <YYYY-MM-DD>

## Drivers

- <need>: <FR, BR or PRD section, or "user"> → <what it rules in or out>

## Choices

### TS-1: <layer>

Choice: <tool and major version>

Why: <driver>

Rejected: <alternative>: <reason>

Checked: <source link and date, or "unverified">

## Conventions

- Branches: <name pattern>
- Commits: <message format, allowed types, scopes>
- Pull requests: <title format, description template, size, merge method>
- Code: <naming, folder structure, imports, errors, tests>
- Tests: <levels, tools, browsers and devices, performance and accessibility checks and their budgets>
- Dependency updates: <tool, schedule, grouping, cooldown, how majors and security updates are handled, who merges>
- Language: <code, comments, docs, UI>
- Suggested skills: <skill: when to use it>
- Local checks: <which check runs on save, before commit, on commit, before push>
- Required for merge: <checks that must pass on a pull request>

## Not needed

- <layer or tool a reader would expect>: <why the MVP works without it>

## Constraints

## Costs

- <service>: <price or free tier limit, and what happens above it>

## Risks

- <risk>: <smallest experiment that would confirm or remove it>

## PRD changes needed

## Open questions

- TQ-1: <question>: <why it matters, and which TS it could change>
```

## 5. Check and finish

Read the file back and fix what fails:

- Every driver is met by a choice or listed in Risks.
- Every NFR has a way to be checked (a test, a measurement or a monitor) or is listed in Risks.
- The user confirmed every line under Conventions, including the suggested skills, or it is an open question.
- Every choice was confirmed by the user and has a driver. For checks, catching mistakes early is enough.
- The choices work together, and each one is checked or marked `unverified`.
- Every technical constraint from the PRD is respected or the conflict is in Risks.

If a fix needs a decision, ask the user instead of choosing.

Finish with the file path, the status and the open questions. When the status is `Ready`, say that the next step is `/pixelite-design`. Do not start it.
