---
name: pixelite-shape
description: Discuss an idea from a Markdown file, one question at a time, and write docs/shape-notes.md before any PRD or code.
argument-hint: <path-to-idea.md>
disable-model-invocation: true
---

# Shape

Turn a rough idea into agreed notes that a later PRD can be built on. The result records decisions and unknowns. It is not a spec and not code.

Idea file: $ARGUMENTS

## Rules

- Do not write code, create project files or propose a stack, library or architecture. The only file you write is `docs/shape-notes.md`.
- If the user states a technical constraint ("must run on iOS"), record it under Constraints and go back to the product.
- Never fill a gap yourself. What the file does not say and the user has not confirmed is an open question.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Write the notes in English, whatever the language of the idea file or the conversation. Text the product shows to its users, and quotes of it, stay in the product's language.

## 1. Read the idea

- No path above: ask for it and stop. File not found: say so and stop.
- If `docs/shape-notes.md` already exists, read it and ask whether to continue from it or start over. Never overwrite it without that answer.

## 2. Confirm understanding

Summarize the idea in exactly three sentences: who it is for, what problem they have, what the product does about it. Say which parts are your guess. Then wait. Correct the summary until the user confirms it, and only then ask the first question.

## 3. Interview

One question per message. With each question give your recommended answer and one sentence why, so the user can just accept it. Skip what the file or an earlier answer already settles.

Cover these in order, because later answers depend on earlier ones:

1. **User**: one primary user and the situation in which they reach for the product.
2. **Problem**: what they do today, how often, and why that is not enough.
3. **Main flow**: the steps from opening the product to getting value.
4. **Interface**: skip it for a product with no screen (a CLI, a library, an API). Otherwise ask what the user sees and uses: the screens the main flow needs, the device and screen size, and how it should look and feel (plain and functional, a dashboard, like a named product). Ask whether there is a design, brand colors or a UI kit to follow, and whether accessibility or a second interface language matters. Ask for each screen what the user sees while it loads, when it has no data and when something fails, because those states are part of the experience. Record wishes as wishes. A library or framework the user names goes under Constraints, as for any other technical constraint.
5. **Quality targets**: how well the product must work, as numbers or lists, not adjectives. Skip the items that do not apply (a CLI has no browsers). One question per item:
   - **Browsers and devices**: which browsers and operating systems, from which version (for example the last 2 versions of Chrome, Safari and Firefox, or iOS 16+), phone, tablet and desktop, the smallest screen width, touch or mouse and keyboard. Ask about the real audience, not about everything.
   - **Performance**: how fast it must feel, and on what device and connection (for example a mid-range phone on 4G). For a public web page, ask whether Core Web Vitals targets apply (LCP, INP, CLS), and whether a weak or flaky network must work.
   - **Accessibility**: the level to meet (for example WCAG 2.2 AA) and whether keyboard-only and screen reader use is required.
   - **Findability and sharing**: search engine visibility and link previews, only for a public site.
   - **Quality checks and monitoring**: how the owner wants to learn about errors and usage after launch, and what must be tested at which level (logic, whole flows in a browser, accessibility).
   Record each answer as a target the owner can check. "Fast" is not a target, so ask for a concrete example or number. If the user does not know, record the default you recommended and mark it as a guess.
6. **MVP scope**: the smallest set that delivers the main flow. For each feature ask: does the flow work without it? If it does, it is out.
7. **Non-goals**: what the MVP deliberately will not do, especially things a reader would expect.
8. **Business rules**: calculations, validation, permissions, edge cases, data that must never be wrong or leak. Ask for a worked example when a rule involves numbers or states.
9. **Risks**: assumptions that could be false, missing data, legal or privacy issues, dependence on outside services.

While interviewing:

- When an answer contradicts the file or an earlier answer, say so at once: quote both statements and ask which one holds.
- When an answer is vague ("fast", "simple", "for everyone"), ask for a concrete example.
- Push back when you see a real weakness, once, with the reason. The user decides.
- "I don't know" is a valid answer. Record it as an open question and move on.
- If the user wants to stop, go to step 4 and list the uncovered topics as open questions.

## 4. Write the notes

First check that every MVP item serves the main flow, that every screen in the Interface section is used by a main flow step, that every quality target can be checked by someone, and that nothing is both in scope and a non-goal. Raise any conflict with the user. A conflict they leave unresolved goes to Open questions with both sides.

Then write `docs/shape-notes.md` from this template, creating `docs/` if needed. Use short bullets and the user's own terms. Write "None" in an empty section.

```markdown
# Shape notes: <idea name>

Source: <path to the idea file>
Date: <YYYY-MM-DD>

## Summary

<the three confirmed sentences, updated if the interview changed them>

## User

## Problem

## Main flow

## Interface

<screens and their loading, empty and error states, device, look and feel; "None" for a product with no screen>

## Quality targets

<browsers and devices with minimum versions, performance targets and the device and network they apply to, accessibility level, search and sharing, monitoring and test levels; each as something checkable; "None" for items that do not apply>

## MVP scope

## Non-goals

## Business rules

## Constraints

## Risks

## Open questions

- <question>: <why it matters, and whether it blocks the PRD>
```

Finish with the file path and the open questions that block the PRD. Do not start the PRD.
