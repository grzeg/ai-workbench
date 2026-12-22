---
name: pixelite-roadmap
description: Turn docs/prd.md and docs/tech-stack.md into docs/roadmap.md, an ordered list of vertical slices with dependencies and a clear done condition.
disable-model-invocation: true
---

# Roadmap

Split the MVP into ordered slices that can each be built, checked and shown on their own. The roadmap says what comes in which order and why. It is not a task list, a technical design or code.

Inputs: `docs/prd.md`, `docs/tech-stack.md` and `docs/design.md`

## Rules

- Do not write code, create project files or split slices into tasks. The only file you write is `docs/roadmap.md`. Leave the PRD and the tech stack as they are.
- The scope is the PRD. Do not add features, and do not schedule non-goals.
- Never put anything online yourself: no tunnel, no deployment, no installed tool. A client demo is only offered, and recorded after the user agrees.
- No dates, estimates or effort points. The order and the done conditions carry the plan.
- Refer to requirements, rules and choices by number (FR-1, NFR-1, BR-1, TS-1) instead of copying their text, so that the files cannot drift apart.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Write the file in English, whatever the language of the PRD or the conversation. Text the product shows to its users, and quotes of it, stay in the product's language.

## 1. Read the inputs

- One of the files is missing: say which, suggest `/pixelite-prd`, `/pixelite-tech-stack` or `/pixelite-design`, and stop.
- One of them is `Draft`, or the tech stack lists PRD changes needed: name the open items and the requirements they touch, and ask whether to continue or settle them first.
- The design refers to an FR, BR or TS number that no longer exists, or lists tech stack or PRD changes needed: say so and ask whether to update that file first.
- The tech stack refers to a requirement the PRD no longer has, or a new requirement needs something no choice covers: say so and ask whether to update the tech stack first.
- The tech stack has no Conventions section: say so and ask whether to update it with `/pixelite-tech-stack` first or continue without.
- If `docs/roadmap.md` already exists, read it and ask whether to update it or start over. Never overwrite it without that answer. When updating, keep existing slice numbers and statuses, give new slices the next free number and do not reuse removed ones. If a requirement in a `done` slice changed, put the change in a new slice instead of rewriting history.

## 2. Draft the slices

**Foundation (S-1)** is the thinnest version of the product that runs end to end on the chosen stack: the project set up, the checks working, and one trivial screen or response deployed where the stack says. It also puts the Conventions from the tech stack to work: they are written in `AGENTS.md`, the local checks run, the required checks run in CI, and the dependency update tool is configured as the Conventions say. When the PRD has NFRs, it also sets up the tools that measure them (the test levels, the browsers the tests run on, the performance and accessibility checks, error monitoring) so that later slices are checked against them from the start. Making them required on the main branch is a repository setting that the user changes, or approves first. It also creates the environments and the configuration that the design marks `Needed from: start` (for example local and production, with the secrets kept out of the repository), and one release and rollback done once. Apart from that, it contains only what the next slice needs. Login, and each entity of the data model with its migration, come with the first slice that uses them. The design is followed, but a slice does not build the whole data model up front. A component library does not: when the tech stack chose one, the next slice sets it up (see below).

**UI shell (S-2)**: when the tech stack has an Interface choice, the second slice sets up the interface once: the chosen styling and components, a page layout with navigation, and the base parts every screen reuses (form fields with required marks, buttons, error and success messages that keep what the user typed). It ends with the one trivial screen from S-1 built from these parts. Later slices build their screens from them and do not style on their own. Skip it when the product has no screen.

**Every other slice is vertical**: it goes through all the layers it needs and ends with something the user can do or see. "Database" or "all forms" is not a slice, because nobody can check its value until other parts exist.

A slice is the right size when one sentence says what the user can do after it. Split it when the sentence needs "and". Merge it when it cannot be shown without the next one. When one requirement is too large for a slice, divide its acceptance criteria between slices.

Order them by these rules, the first one that applies wins:

1. A slice comes after the slices it depends on.
2. A risk that could change the stack or the scope is checked early, while changing course is cheap. If the tech stack names an experiment for it, the experiment is part of the slice or a slice of its own.
3. The shortest complete path through the main flow comes before extra cases and improvements.

A slice blocked by an open question (Q or TQ) says so and goes as late as its dependents allow. If a question blocks S-1, nothing can start: ask the user to settle it in step 3 before anything else. The answer to a Q belongs in the PRD and to a TQ in the tech stack, so point to the skill that updates that file.

## 3. Agree on the order

Show the whole draft in one message: for each slice its number, the one-sentence outcome, its requirements and dependencies. Point out the one or two ordering decisions that could reasonably go the other way, with your recommendation. Wait for the user to confirm or change it.

Then ask about what is still unclear, one question per message, with your recommended answer and one sentence why. "I don't know" is a valid answer. Record it as an open question.

If the user's change breaks a dependency, say which one and what would have to move. If the user wants to cut or add scope, suggest updating the PRD with `/pixelite-prd` first, because the roadmap follows it.

### Client demo

Offer a demo for the client after the first slice that leaves something the product owner can click through and be shown, while the app is not yet on production hosting by then. When updating a roadmap, a `done` slice that meets this counts too. Put the offer in its own message after the order is agreed, and wait for the answer. A demo is not part of the scope: without a yes, leave it out.

Offer these, with the cost and the work of each in one short comparison:

1. **On a laptop**: show it in a meeting or over screen sharing. No cost, nothing is exposed.
2. **Temporary tunnel**, for example Cloudflare Quick Tunnel: no account, a random address that works only while the process runs, meant for testing only. No hosting cost, but the checklist below has to pass first.
3. **Permanent hosting** on a VPS or a PaaS: a monthly cost or a limited free plan, and the most work. It is a deployment slice of its own, not a demo. If no TS choice covers it, suggest `/pixelite-tech-stack` first.

Before you recommend a tunnel tool or a hosting platform, check its current official documentation and the project documents: whether the free plan allows commercial use, and whether it can run the whole stack, such as background processes and the database. Mark what you could not check as `unverified`.

Tunnel checklist:

- [ ] Only the public application is exposed: never the backend, the shop admin, the database or the development mailbox.
- [ ] Admin panels and their APIs are blocked. Watch for a CMS built into the application that lets a stranger create the first account.
- [ ] A production build is served, not the development server.
- [ ] The blocks also hold for address variants: language prefix, upper case, percent-encoding, double slash.
- [ ] The image optimizer refuses addresses from the local network.
- [ ] Payments use test keys only, and the repository holds no secrets.
- [ ] Checked through the public address: blocked paths return 404, and the client's main path works.
- [ ] The project owner has been told that the link is public, what unfinished parts the client will see, and how to turn the tunnel off.

Installing the tunnel tool is left to the user, or done only after they approve it.

## 4. Write the file

Write `docs/roadmap.md` from this template, creating `docs/` if needed. Write "None" in an empty section.

```markdown
# Roadmap: <product name>

Sources: <path to the PRD>, <path to the tech stack>

Date: <YYYY-MM-DD>

## Slices

### S-1: Foundation

Status: <todo | in progress | done>

Outcome: <one sentence: what runs, and where>

Covers: <TS and DS numbers>

Depends on: None

Blocked by: <Q or TQ numbers; omit the line when nothing blocks it>

Done when:

- [ ] <check with a clear pass or fail>
- [ ] `AGENTS.md` states the conventions from the tech stack: branches, commits, pull requests, code, language and suggested skills
- [ ] The local checks run at the agreed moments
- [ ] A pull request cannot be merged while a required check fails

### S-2: <short name>

Status: <todo | in progress | done>

Outcome: <one sentence: what the user can do after it>

Covers: <FR, NFR and BR numbers, TS and DS numbers used for the first time>

Depends on: <S numbers>

Blocked by: <Q or TQ numbers; omit the line when nothing blocks it>

Done when:

- [ ] <FR number>: all acceptance criteria pass, or the ones this slice covers
- [ ] <NFR number>: the target is met on the screens this slice adds (browsers, devices, performance, accessibility)
- [ ] <check the PRD does not have, such as a risk experiment>

## Client demos

### D-1: after S-<number>

Status: <todo | done>

Option: <laptop | temporary tunnel>

Done when:

- [ ] <laptop: what the owner is shown; tunnel: every item of the tunnel checklist, copied in full>

## Order rationale

- <decision>: <why this order>

## Not scheduled

- <FR number>: <why, and what has to happen first>

## Open questions

- RQ-1: <question>: <why it matters, and which slice it affects>
```

## 5. Check and finish

Read the file back and fix what fails:

- Every FR, with all its acceptance criteria, is in a slice or under Not scheduled. No criterion is in two slices.
- Every NFR is in the Done when of the first slice where it can fail, and again in each later slice that adds a screen or flow it applies to. A product-wide NFR (browser support, accessibility level, a performance budget) is not checked once and forgotten.
- Every constraint that can be tested (device, offline use, privacy) is in the Done when of the first slice where it can fail. Constraints have no acceptance criteria of their own, so they are easy to lose.
- Every business rule is in the slice that first needs it, and every TS choice and every DS decision (module, entity, contract, access rule, environment) is in the slice that first uses it. No DS number is left out: one that no slice uses is raised with the user.
- Dependencies point only to earlier slices.
- Every client demo was approved by the user, and a tunnel demo carries the whole tunnel checklist.
- Every slice after S-1 ends with something the user can do or see, or with the result of a risk experiment.
- When the tech stack has an Interface choice, the UI shell slice exists and every slice that adds a screen depends on it.
- When all slices are done, the whole main flow works and the success criteria from the PRD can be checked.

If a fix needs a decision, ask the user instead of choosing.

Finish with the file path, the first slice to build and the open questions that block any slice. Name `/pixelite-build S-1` as the next step. Do not start building.
