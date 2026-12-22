#!/usr/bin/env python3
"""PreToolUse hook: no merge to main/master without a passing review of the PR head.

The `pr-reviewer` subagent leaves the proof: a GitHub review whose body holds
`<!-- ai-review sha=<head sha> verdict=pass -->`. A guardrail for the agent, not
a security boundary: it does not see merges made outside the agent.
"""

import json
import re
import shlex
import subprocess
import sys

PROTECTED = ("main", "master")
TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")
# `gh pr merge` flags that take a value, so the value is not read as the PR.
VALUE_FLAGS = ("-b", "--body", "-F", "--body-file", "-t", "--subject", "-A",
               "--author-email", "--match-head-commit", "-R", "--repo")
HOW = ("Spawn the `pr-reviewer` subagent for this PR, fix the blockers it reports, "
       "then merge again.")


def deny(reason):
    print(f"Blocked: {reason}", file=sys.stderr)
    sys.exit(2)


def run(args, cwd):
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def segments(command):
    """Split a shell command into simple commands, without heredoc bodies."""
    command = re.sub(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n\s*\2(?=\n|$)", r"\3",
                     command, flags=re.S)
    command = command.replace("\\\n", " ").replace("\n", " ; ")
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split = True
    current = []
    for token in lexer:
        if token and set(token) <= set(";&|()"):
            yield current
            current = []
        else:
            current.append(token)
    yield current


def check_pr(args, repo, cwd):
    if "--disable-auto" in args:
        return
    if "--auto" in args:
        deny("`--auto` can merge commits pushed after the review. Merge without it.")
    selector, skip = [], False
    for index, arg in enumerate(args):
        if skip:
            skip = False
        elif arg in VALUE_FLAGS:
            skip = True
            if arg in ("-R", "--repo"):
                repo = args[index + 1:index + 2]
        elif arg.startswith("--repo="):
            repo = [arg.split("=", 1)[1]]
        elif not arg.startswith(("-", ">", "<")):
            selector.append(arg)
    view = ["gh", "pr", "view", *selector[:1], "--json", "number,baseRefName,headRefOid,reviews"]
    if repo:
        view += ["--repo", repo[0]]
    output = run(view, cwd)
    if output is None:
        deny("cannot read the PR with `gh pr view`, so the review cannot be checked.")
    pr = json.loads(output)
    if pr["baseRefName"] not in PROTECTED:
        return
    head = pr["headRefOid"]
    marker = re.compile(rf"<!-- ai-review sha={head} verdict=(pass|fail) -->")
    verdicts = []
    for review in pr["reviews"]:
        found = marker.search(review.get("body") or "")
        if found and review.get("authorAssociation") in TRUSTED:
            verdicts.append((review.get("submittedAt") or "", found[1]))
    if not verdicts:
        deny(f"PR #{pr['number']} has no review of commit {head[:7]}. {HOW}")
    if max(verdicts)[1] != "pass":
        deny(f"the review of PR #{pr['number']} at {head[:7]} found blockers. {HOW}")


def check_bash(command, cwd):
    branch = None  # set when the command itself switches branches
    pushed = False
    for words in segments(command):
        while words and re.match(r"\w+=", words[0]):
            words = words[1:]
        if not words:
            continue
        program, args = words[0].rsplit("/", 1)[-1], words[1:]
        if program == "cd" and args:
            cwd = run(["sh", "-c", f"cd {shlex.quote(args[0])} 2>/dev/null && pwd"], cwd) or cwd
        elif program == "git":
            where = cwd
            while len(args) > 1 and args[0] in ("-C", "-c"):
                if args[0] == "-C":
                    where = args[1] if args[1].startswith("/") else f"{cwd}/{args[1]}"
                args = args[2:]
            if not args:
                continue
            action, rest = args[0], args[1:]
            names = [a for a in rest if not a.startswith("-")]
            if action == "push":
                pushed = True
            elif action in ("checkout", "switch") and names:
                branch = names[0]
            elif action == "merge":
                on = branch or run(["git", "symbolic-ref", "--short", "HEAD"], where)
                updating = {"--abort", "--quit", "--ff-only"} & set(rest) or names == [f"origin/{on}"]
                if on in PROTECTED and not updating:
                    deny(f"no local merge into {on}. Open a PR and merge it with `gh pr merge`.")
        elif program == "gh":
            repo = []
            while len(args) > 1 and args[0] in ("-R", "--repo"):
                repo, args = [args[1]], args[2:]
            if args[:2] == ["pr", "merge"]:
                if pushed:
                    deny("push and merge in one command. Push first, review, then merge.")
                check_pr(args[2:], repo, cwd)
            elif args[:1] == ["api"] and any(
                    re.search(r"pulls/\d+/merge|/merges$|mergePullRequest|enablePullRequestAutoMerge", a)
                    for a in args):
                deny("no merge through `gh api`. Use `gh pr merge`.")


def main():
    try:
        event = json.load(sys.stdin)
        tool = event.get("tool_name", "")
        if tool.startswith("mcp__"):
            if re.search(r"merge_?pull_?request|pull_?request_?(auto_?)?merge|merge_pr", tool, re.I):
                deny(f"`{tool}` skips the review check. Use `gh pr merge`.")
            return
        command = event.get("tool_input", {}).get("command", "")
        if "merge" in command.lower():
            check_bash(command, event.get("cwd") or ".")
    except Exception as error:  # fail closed: a crash (exit 1) would let the merge run
        deny(f"the review check failed: {error}")


if __name__ == "__main__":
    main()
