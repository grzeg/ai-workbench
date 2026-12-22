---
name: pixelite-prd
description: Turn docs/shape-notes.md from pixelite-shape into docs/prd.md with numbered requirements and acceptance criteria, resolving blocking questions one at a time.
argument-hint: "[path-to-shape-notes.md]"
disable-model-invocation: true
---

# PRD

Turn agreed shape notes into a PRD that tasks and tests can be built from. The PRD says what the product does and why. It is not a technical design, a task list or code.

Shape notes: $ARGUMENTS (default when empty: `docs/shape-notes.md`)

## Rules

- Do not write code, create project files or propose a stack, library, architecture or data model. The only file you write is `docs/prd.md`. Leave the shape notes as they are.
- Copy technical constraints from the notes. Do not add to them or design around them.
- The notes are already agreed, so do not repeat the interview. Ask only about what blocks a requirement or what the notes do not cover.
- Never fill a gap yourself. Every requirement, number and rule comes from the notes or from an answer the user gave you. The rest is an open question.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Write the PRD in English, whatever the language of the notes or the conversation. Text the product shows to its users, and quotes of it, stay in the product's language.

## 1. Read the notes

- File not found: say so, suggest running `/pixelite-shape <path-to-idea.md>` first, and stop.
- If `docs/prd.md` already exists, read it and ask whether to update it or start over. Never overwrite it without that answer. When updating, keep existing FR numbers: tasks and tests may refer to them. New requirements get the next free number, and the number of a removed one is not reused.
- Read the source idea file named in the notes if it exists, for context only. Where the two differ, the notes win.

## 2. Find the gaps

Go through the notes and collect:

1. Open questions marked as blocking the PRD.
2. Contradictions, such as an item both in MVP scope and in Non-goals, or a main flow step that no MVP item covers.
3. MVP items or business rules too vague to test: you cannot say what a tester would do and what they should see.
4. Quality targets in the notes that nobody could check (no number, no named browser or device, no accessibility level), or that the notes leave out although the product is a web or mobile screen product: browsers and devices, performance, accessibility.
5. Missing success criteria: how the user will know the MVP works for its primary user. The shape notes have no section for this, so ask unless they mention it.

Tell the user in a few lines how many questions there are and what they concern. With no gaps, say so and go to step 4.

## 3. Resolve the gaps

One question per message, blocking ones first. With each question give your recommended answer and one sentence why, so the user can just accept it. Drop questions that an earlier answer settles.

- Contradiction: quote both statements and ask which one holds.
- Vague rule: ask for a worked example with concrete input and result.
- New feature idea: ask whether the main flow works without it. If it does, it goes to Non-goals, unless the user decides otherwise.
- "I don't know" is a valid answer. Record it as an open question and move on.
- If the user wants to stop, go to step 4 and list the unanswered questions as open.

## 4. Write the PRD

Write `docs/prd.md` from the template below, creating `docs/` if needed. Use the user's own terms, one term per concept. Write "None" in an empty section.

Requirements:

- One requirement is one behavior the user can observe. Split anything joined by "and" that could ship separately.
- Order them by the main flow.
- Acceptance criteria are checks with a clear pass or fail. Include the error, empty and limit cases that the notes or answers settle. If such a case matters and nobody has decided it, make it an open question.
- When a business rule has a worked example, use its numbers in a criterion.
- For a requirement with a screen, add criteria for the loading, empty and error states that the notes or answers settle.
- Quality targets become non-functional requirements (NFR). One NFR is one measurable target with the conditions it holds under (browser and version, device, network, page or flow). "Fast" is not an NFR, "LCP at most 2.5 s on a mid-range phone on 4G for the home page" is. Number them NFR-1, NFR-2 and so on, keep the numbers when updating, and give each a check with a clear pass or fail. State the tool or method only when the notes name it, because choosing tools belongs to the tech stack.
- A requirement that depends on an open question names it (`Blocked by: Q-1`) and gets criteria only for the settled part.

Status is `Draft` while an open question blocks a requirement, or while a question the notes marked as blocking the PRD is still open. Otherwise it is `Ready`.

```markdown
# PRD: <product name>

Status: <Draft | Ready>
Source: <path to the shape notes>
Date: <YYYY-MM-DD>

## Summary

## User and problem

## Success criteria

- <observable result for the primary user>

## Main flow

1. <step>

## Functional requirements

### FR-1: <short name>

<what the user can do or what the product does>

Source: <section of the shape notes, or "PRD interview">

Blocked by: <Q numbers; omit the line when nothing blocks it>

Acceptance criteria:

- [ ] <check with a clear pass or fail>

## Non-functional requirements

### NFR-1: <short name>

<measurable target and the conditions it holds under>

Source: <section of the shape notes, or "PRD interview">

Applies to: <FR numbers, or "whole product">

Blocked by: <Q numbers; omit the line when nothing blocks it>

Acceptance criteria:

- [ ] <check with a clear pass or fail>

## Business rules

- BR-1: <rule, with its worked example if there is one> (applies to: <FR numbers>)

## Non-goals

## Constraints

## Risks

## Decisions made after shaping

- <decision>: <what it settles or changes in the shape notes>

## Open questions

- Q-1: <question>: <why it matters, and which FR it blocks, if any>
```

## 5. Check and finish

Read the file back and fix what fails. A decision the user made in step 3 overrides the notes; it must be listed under Decisions made after shaping.

- Every MVP item and every main flow step is covered by at least one FR.
- Every FR serves the main flow, and none of them is a non-goal.
- Every business rule, non-goal, constraint, risk and unresolved question from the notes is in the PRD. The Interface section is too: a screen the user needs becomes part of an FR, a wish about look and feel goes under Constraints, and the Quality targets section becomes NFRs.
- Nothing in the PRD lacks a source in the notes or in the user's answers.

If a fix needs a decision, ask the user instead of choosing.

Finish with the file path, the status and the open questions that block requirements. Do not start on the stack, tasks or code.
