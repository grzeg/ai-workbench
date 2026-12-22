---
name: pixelite-write-tests
description: Write or improve tests for a piece of code or a requirement, in the project's own test setup and style: what to test, what to leave out, and proof that the tests fail when the behavior breaks. Use when asked to add tests or when new logic has none.
argument-hint: "[file, function, FR number or behavior]"
---

# Write tests

Write tests that protect behavior a user or a caller depends on. A test that cannot fail, or that fails when the code is only refactored, is worse than no test.

Target: $ARGUMENTS (default when empty: the code in the current diff that has no test)

## Rules

- Use the test tools the project already has. Do not add a test library, a runner or a plugin without asking.
- Copy the style of the existing tests: file location, names, helpers, how data is set up. If there are no tests yet, say so and ask which tools to use. Check `AGENTS.md` and the tech stack first.
- Test behavior, not implementation. Do not assert on private functions, internal state, call counts of your own code or exact class names.
- Never change the code under test to make a test pass, unless you found a real bug. Report the bug and the fix separately.
- Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Test names, comments and code are in English.

## 1. Understand the target

- Read the code, the neighbouring tests, the test config and the commands in `AGENTS.md` (fall back to `package.json` scripts).
- When the target is an FR or a BR, read it in `docs/prd.md`. Its acceptance criteria and worked examples are the first test cases, with their exact numbers.
- If a library API is unfamiliar, check its current documentation first (the `context7-mcp` skill, if available), because test libraries change.

## 2. Pick the level

Choose the cheapest level that can catch the failure:

- **Unit**: pure logic, calculations, validation, parsing, state transitions.
- **Component** (for example Testing Library): what the user sees and does in one component. Query by role, label and text, the way a user finds things. Use test ids only when nothing else works.
- **End to end** (for example Playwright): a whole flow across pages, the server and the data, for the main flow and for what must never break. Keep these few.

## 3. Decide the cases

List the cases in a few lines before you write them, and show them if the list is long:

- the normal path, with the example from the requirement if there is one
- each business rule, with values at and around its limits
- empty, error and loading states
- invalid input and permission failures where the code has them
- a regression case for every bug fixed

Leave out: third-party library behavior, styling and layout, trivial getters, snapshots of large structures, and anything the type system already guarantees.

## 4. Write them

- One behavior per test. The name says the behavior and the situation, not the function name.
- Arrange, act, assert, in that order, with only the data the test needs.
- No waiting on timers: use the tool's async helpers or fake timers. No dependence on test order, the clock, the network or the machine.
- Fake only the boundary (network, time, randomness, a payment provider). Do not fake the code you are testing.
- No snapshot as the only assertion.

## 5. Prove they work

- Run the new tests, then the whole test suite. Say what failed.
- For each important test, break the behavior on purpose in the code (flip a condition, change a number), check that the test fails, and restore the code. If a test still passes, fix or delete it.
- Run the formatter and linter from `AGENTS.md` on the test files.

## 6. Report

List the files, the cases covered, the cases you left out and why, and the command to run them. Say if any proof step was not done. Do not commit unless asked.
