---
name: pixelite-new-component
description: Create a new UI component the way this project already builds them: the component, its test, a story if the project uses Storybook, and the export. Use when asked to add or scaffold a component.
argument-hint: "<ComponentName> [what it does]"
---

# New component

Add one component that looks like it was written by the same hand as the rest of the project. The pattern comes from the project, not from this skill.

Component: $ARGUMENTS

## Rules

- Do not invent a pattern. Find it in `AGENTS.md` and in two or three similar components, and copy it: folder layout, file names, how props are typed, how styles are written, how it is exported.
- If the project has no components yet or the existing ones disagree, stop and ask which pattern to use, with your recommendation. When the choice is settled, write it down in `AGENTS.md` only if the user agrees.
- No new dependency without asking. Use the project's existing design tokens, components and utilities instead of new ones.
- Build only the component that was asked for. Do not add props or variants "for later".
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Code, comments and names are in English. Text the product shows to its users stays in the product's language, and is never invented: if the text or data is missing, ask or leave a clearly marked TODO.

## 1. Find the pattern

- Read `AGENTS.md`, the tech stack (`docs/tech-stack.md` if it exists) and two or three components that are closest to the new one.
- Note: where components live, one file or a folder, naming, props typing, styling method, state and data approach, test location and tools, story format, export style (barrel file or direct).
- If the component comes from a requirement, read its FR and acceptance criteria in `docs/prd.md`.

## 2. Settle the missing facts

Ask only what you cannot read from the request or the code, one question per message, with a recommended answer: the name and location, the props and their meaning, which states it has (loading, empty, error, disabled), and whether it holds state or only displays data.

## 3. Create the files

Create what the pattern has, and nothing else:

1. **The component.** Semantic HTML first (a `button` for an action, a `label` for an input, headings in order). Keyboard use and visible focus. An accessible name for every control and image. Contrast from the design tokens. Handle the states that were settled in step 2.
2. **The test**, modeled on the neighbouring tests. If the `pixelite-write-tests` skill is available, use it. Cover what the user sees and does: the main rendering, each state, each interaction.
3. **The story**, only if the project uses Storybook or a similar tool. One story per meaningful state.
4. **The export**, only in the way the project does it.

## 4. Check

- Run the formatter, linter, type check and the new tests from `AGENTS.md`. Fix failures.
- If the project has a dev server or a story tool and you can run it, look at the component in the browser, including the keyboard path. Say so if you could not.

## 5. Report

List the files created, the props, and the states covered. Name anything you assumed or left as a TODO. Do not commit unless asked.
