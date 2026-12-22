---
name: pixelite-pr-review
description: Review a PR, branch or the current diff for logic bugs, security, performance, tests, types and project conventions, with extra checks for React/TypeScript and accessibility when the diff has them. Use when asked to review a PR, branch, diff or changed files. Posts PR findings as inline comments on GitHub, fixes simple ones and prints a summary report in the terminal.
---

# PR review

Review the change as a senior engineer. Report problems only: no praise, no filler. If the caller says not to edit or not to post, skip that step; the rest still applies.

Always talk to the developer in Polish (questions, progress notes and reports), even when the command, its argument, the files or the tool output are in English. Code, identifiers, file paths and suggested code stay in English, and so do any comments or docs you suggest.

## 1. Get the change

- PR number or URL: `gh pr diff <n>` and `gh pr view <n>`.
- Branch: `git diff <base>...<branch>`.
- Nothing given: `git diff` plus staged changes against the default branch.
- Skip generated files, lockfiles and snapshots unless they look wrong.

## 2. Run the project checks

Read the commands from `AGENTS.md` (fall back to `package.json` scripts or the project's own task runner). Run type check, lint and tests if they exist and are cheap. Attach failures to the report. If no commands are documented, say so and continue with the diff only.

## 3. Review by risk, not by file order

On a large diff, start with the riskiest code (business logic, state, async, data flow, permissions, boundaries between layers), then everything else, cosmetics last. If the PR is too large to review well, say so and suggest how to split it before continuing.

Check, in this order:

1. **Correctness**: edge cases, race conditions, error handling, loading / empty / error states, data loss.
2. **Security**: injection, XSS, unvalidated input, broken permission checks, secrets in code or in the client bundle.
3. **Performance**: needless work, N+1 queries, waterfalls, heavy imports, memory leaks.
4. **Tests and types**: new logic without a test, tests that assert nothing, `any`, unsafe casts, ignored type errors.
5. **React** (only when the diff has React):
   - `useEffect` used where it is not needed (derived state, fetch in effect, syncing state instead of computing in render)
   - stale closures and missing or wrong dependencies
   - bad `key` (index keys), unstable object / function references breaking memoization
   - server / client boundaries: needless `"use client"`, server code leaking to the client, hydration mismatch (browser-only values read during render)
   - re-renders, bundle size, layout shift
6. **Accessibility** (only when the diff has UI): semantic HTML, keyboard support, focus, labels, contrast, ARIA misuse.
7. **Conventions**: compare the change with the Conventions in `AGENTS.md`: branch name, commit messages, PR title and description, naming, folder structure, imports. Report only deviations from the written rules, as **nit**, or **important** when the same deviation repeats. If `AGENTS.md` has no conventions, say so once.

Only report what you can point to in the diff. If unsure, say what you could not verify instead of asserting.

## 4. Severity

- **blocker** (blocks merge): a bug or data loss, a security issue, an accessibility regression on key elements, new business logic without a test.
- **important**: should be fixed, but does not break behavior now.
- **nit**: style or preference. Keep to a few, and skip what the formatter or linter already enforces.

## 5. Post to GitHub

Only when the change is a pull request. Post one review with event `COMMENT`, never approve or request changes. A finding on a line of the diff goes into `comments`, the rest into `body`. Do this before any fix, so the comments match the reviewed commit.

```bash
gh api repos/{owner}/{repo}/pulls/<n>/reviews --method POST --input - <<'JSON'
{
  "commit_id": "<headRefOid>",
  "event": "COMMENT",
  "body": "<summary>",
  "comments": [
    { "path": "src/file.ts", "line": 42, "side": "RIGHT", "body": "BLOCKER: <problem>. <fix>." }
  ]
}
JSON
```

Write comments in English. Do not repeat a finding that an earlier review already raised on the same line.

## 6. Fix the simple findings

A finding is simple when all of these hold: one obvious fix, a few lines in one file, no change in intended behavior, API or dependencies. Examples: typo, unused import, wrong `key`, missing `alt` or label, lint error. Everything else stays a finding, including anything that needs a decision.

- Fix only when the reviewed branch is checked out and the file has no uncommitted changes. Otherwise skip and say why.
- After fixing, run the checks again.
- Leave the fixes uncommitted. Commit and push only when the user asks.

## 7. Terminal report

Always end with this summary, in Polish:

```text
Summary: <one line: scope and overall verdict>
Checks: tsc ✓ | lint ✗ (3) | tests ✓   (or "not run: <reason>")
Count: blocker 1 | important 2 | nit 0 | fixed 1
GitHub: <link to the review>   (or "not posted: <reason>")

BLOCKER
- path/to/file.tsx:42 <problem>. Why it matters. Suggested fix.

IMPORTANT
- [fixed] ...

NIT
- ...
```

Omit empty sections. Every finding has `file:line`; fixed ones are marked `[fixed]`. End with the questions you could not answer from the diff, if any.
