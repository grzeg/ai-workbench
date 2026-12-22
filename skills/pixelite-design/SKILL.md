---
name: pixelite-design
description: Turn docs/prd.md and docs/tech-stack.md into docs/design.md, the technical design: modules, data model, contracts, access rules and environments, decided one area at a time.
argument-hint: "[path-to-prd.md]"
disable-model-invocation: true
---

# Design

Decide how the product is put together before any slice is built, so that every slice builds on the same data model, contracts and environments. The design says what the parts are and how they talk. It is not a task list, a roadmap or code.

PRD: $ARGUMENTS (default when empty: `docs/prd.md`). The tech stack is `docs/tech-stack.md`.

## Rules

- Do not write code, scaffold, install packages, create accounts or run migrations. The only file you write is `docs/design.md`. Leave the PRD and the tech stack as they are.
- Every decision answers a need: an FR, NFR, BR, constraint or risk from the PRD, a TS choice, or something the user told you. An area that nothing needs is left out.
- Use only the tools in the tech stack. A decision that needs another tool goes to Tech stack changes needed. Do not add it yourself.
- Prefer the simplest design that meets the PRD: fewer entities, fewer endpoints, fewer environments. Each addition has to earn its place.
- You recommend, the user decides. Record only decisions the user confirmed.
- Never fill a gap yourself. Every field, rule and number comes from the PRD, the tech stack or an answer from the user. The rest is an open question.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Write the file in English, whatever the language of the PRD or the conversation. Text the product shows to its users, and quotes of it, stay in the product's language.

## 1. Read the inputs

- `docs/prd.md` or `docs/tech-stack.md` is missing: say which, suggest `/pixelite-prd` or `/pixelite-tech-stack`, and stop.
- One of them is `Draft`: list the open questions that could change the design, and ask whether to continue or settle them first.
- If `docs/design.md` already exists, read it and ask whether to update it or start over. Never overwrite it without that answer. When updating, keep existing DS numbers, give new decisions the next free number and do not reuse removed ones. A change to a data model that a `done` slice already built is a change on top of it, so say which migration it needs.
- If the repository already contains code, read how data and routes are organized, and ask whether what you found is fixed. A fixed part goes into the file as a constraint and is not discussed again.

## 2. Find what drives the design

List, with numbers: the things the product stores or handles (nouns in the FRs and BRs), who may see or change each, the business rules that must hold at one place, outside services, data that is sensitive or must be deleted, NFRs that shape the design (load, offline use, response time), and the hosting and deployment choices of the tech stack. Leave out what any design would meet.

Ask only about what the PRD and the tech stack do not say and the design depends on, one question per message, with your recommended answer and one sentence why. Typical ones: how long data is kept and who deletes it, who the roles are, whether data from before the product exists must be imported, how many environments the user wants and what each costs. "I don't know" is a valid answer. Record it as an open question and move on.

## 3. Decide, one area per message

Go in this order, because later areas depend on earlier ones. Skip areas without a driver.

1. **Modules and boundaries**: the main parts of the code, what each one owns, which parts may call which, and where the business rules live. Follow the structure the framework suggests.
2. **Data model**: the entities, the fields that matter to an FR or BR, keys, relations, required and unique fields, and what happens on delete. For each entity say which FR and BR use it, who owns a record, and how long it is kept. Name the business rules that the database itself enforces and those that code enforces. Ask for a worked example when a rule involves numbers or states. Decide how schema changes reach each environment (migration files in the repository, run on deploy or by hand) and how to undo one.
3. **Contracts**: for every way the outside touches the product (routes, endpoints, server actions, webhooks, events): input, result, errors, who may call it, and whether repeating it is safe. Skip it when the product has none.
4. **Access rules**: the roles, what each may do per FR, how the product recognizes each role (a login, a link token, nothing for anyone), and the place where it is enforced, so that a missing check cannot hide in one screen. If recognizing a role needs something the PRD has no FR for or the tech stack has no choice for (for example a barber login), do not add it: record it under PRD changes needed or Tech stack changes needed.
5. **Validation, errors and background work**: where input is checked, how an error reaches the user, and what runs outside a request (jobs, schedules, retries) with what happens when it fails.
6. **Environments and configuration**: which environments exist (local, preview, staging, production) and why each one is needed, what differs between them, where each gets its data (seed or test data locally, never a copy of production data without a decision on personal data), and the list of configuration values and secrets by name: who supplies them, where they are kept, and that none are in the repository. Also: how a release reaches production, how it is rolled back, and what is backed up and how a restore is tested. Use the hosting and deployment choices of the tech stack, and say when this design needs more than they give.

For each decision give your recommendation, the driver behind it, one realistic alternative, and what the user gives up by not taking it. Merge areas when one decision covers them.

While deciding:

- When the user picks something that conflicts with a driver, say so once and name the requirement. The user decides, and the conflict goes to Risks.
- When a requirement makes the design much more complex or expensive, say what it costs and what would be simpler without it. If the user wants to change the requirement, note it under PRD changes needed and suggest `/pixelite-prd`. Do not change it yourself.
- If the user wants to stop, go to step 4 and list the undecided areas as open questions.

## 4. Write the file

Write `docs/design.md` from this template, creating `docs/` if needed. Use the user's own terms, one term per concept. Write "None" in an empty section.

Status is `Draft` while an open question or a needed change to the PRD or the tech stack could alter a decision. Otherwise it is `Ready`.

```markdown
# Design: <product name>

Status: <Draft | Ready>

Sources: <path to the PRD>, <path to the tech stack>

Date: <YYYY-MM-DD>

## Modules

### DS-1: <module or boundary>

Decision: <what it owns and what it may call>

Why: <driver: FR, NFR, BR, TS or "user">

Rejected: <alternative>: <reason>

## Data model

### DS-2: <entity>

Fields: <name: type, required or optional, unique or not; only those an FR or BR needs>

Relations: <entity: one-to-many, and what happens on delete>

Used by: <FR and BR numbers>

Owner and retention: <who owns a record, how long it is kept, how it is deleted>

Rules: <BR numbers, and whether the database or the code enforces each>

## Contracts

### DS-3: <endpoint, action or event>

Input: <fields>

Result and errors: <what comes back, which errors>

Who may call it: <role or "anyone">

Repeat is safe: <yes | no, and what happens>

Covers: <FR numbers>

## Access rules

### DS-4: <role>

May do: <what, per FR>

Identified by: <how the product knows who it is, for example a login, a link token or none for anyone>

Enforced in: <place>

## Environments and configuration

### DS-5: <environment>

Purpose: <why it exists>

Needed from: <start | later, and what first needs it>

Differs by: <data, services, URL, keys>

Data: <seed, test or none; personal data rules>

### Configuration

- <NAME>: <what it is for, who supplies it, where it is kept>; secret: <yes | no>

### Release and recovery

- Release: <how a change reaches production>
- Rollback: <how it is undone, including a schema change>
- Backup: <what, how often, how a restore is tested>

## Constraints

## Risks

- <risk>: <smallest experiment that would confirm or remove it>

## Tech stack changes needed

## PRD changes needed

## Open questions

- DQ-1: <question>: <why it matters, and which DS it could change>
```

## 5. Check and finish

Read the file back and fix what fails:

- Every FR is served by a contract or a module, and every entity or contract is used by an FR.
- Every BR is enforced somewhere, and the place is named.
- Every role in the PRD has its rules under Access rules, and every contract names who may call it.
- Every role in the design, including one the design introduced, says how it is identified, and that has an FR and a TS choice behind it or is listed under PRD changes needed or Tech stack changes needed.
- Data that is sensitive or personal has an owner, a retention rule and a deletion path.
- Every configuration value and secret is listed by name with no value, and none of them is in the repository.
- Every NFR that shapes the design is met by a decision or is listed in Risks.
- The user confirmed every decision, or it is an open question.
- No decision uses a tool that is not in the tech stack.

If a fix needs a decision, ask the user instead of choosing.

Finish with the file path, the status and the open questions. When the status is `Ready`, say that the next step is `/pixelite-roadmap`. Do not start it.
