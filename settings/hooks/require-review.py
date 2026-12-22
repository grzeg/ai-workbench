#!/usr/bin/env python3
"""PreToolUse hook: no merge to main/master without a passing review of the PR head.

The `pr-reviewer` subagent leaves the proof: a GitHub review whose body holds
`<!-- ai-review sha=<head sha> verdict=pass -->`.

It does not try to understand the shell. A PR merge passes only in one plain form
(`gh pr merge <number> [flags]`, alone on the line); any other command that reads
like a merge is blocked, even if the words are only quoted text. It is a
guardrail for the agent, not a security boundary: a command built to hide the
words, or a merge made outside the agent, gets through.
"""

import json
import os
import re
import shlex
import subprocess
import sys

PROTECTED = ("main", "master")
TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")
SWITCHES = {"-s", "--squash", "-m", "--merge", "-r", "--rebase", "-d", "--delete-branch"}
VALUES = {"-t", "--subject", "-b", "--body", "-F", "--body-file", "--match-head-commit",
          "-R", "--repo"}
FORM = "`gh pr merge <number> --squash`, as the only command"

# Matched against the command with quotes and backslashes removed.
PR_MERGE = re.compile(r"\bgh\b[^\n;&|]*?\bpr\b[^\n;&|]*?\bmerge\b(?![-\w])")
API_MERGE = re.compile(r"pulls/[^/\s]+/merge\b|/merges\b|mergePullRequest|mergeBranch"
                       r"|enablePullRequestAutoMerge|merge_requests/[^/\s]+/merge\b")
GIT = r"\bgit\b((?:[ \t]+(?:-[Cc][ \t]+[^\s;&|]+|--?[\w-]+(?:=[^\s;&|]+)?))*)[ \t]+"
GIT_MERGE = re.compile(GIT + r"(merge|pull)(?![-\w])([^\n;&|()<>`]*)")
MOVES = re.compile(r"(?:^|[;&|(\n])\s*(?:cd|pushd)\b|" + GIT + r"(?:checkout|switch)(?![-\w])"
                   r"|\bgh\b[^\n;&|]*\bcheckout\b")
# An escaped character, '...' or "..." (group 1), as the shell reads them.
QUOTED = re.compile(r"""\\.|'[^']*'|"((?:\\.|[^"\\])*)\"""", re.S)
MCP_MERGE = re.compile(r"^(merge(pullrequest|mergerequest|branch|pr$)|enable\w*automerge)")


def deny(reason):
    print(f"Blocked: {reason}", file=sys.stderr)
    sys.exit(2)


def run(args, cwd):
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def plain_pr_merge(command):
    """(number, repo) for the one allowed form, "harmless" for help, else None."""
    command = re.sub(r"[ \t]+2>&1\s*$", "", command.strip())
    # Anything the shell would expand or chain is not plain. Quoted text is dropped in
    # one left-to-right pass, so an apostrophe inside "..." does not open a quote.
    bare = QUOTED.sub(lambda m: "$" if m[1] and re.search(r"[$`]", m[1]) else "_", command)
    if re.search(r"[\n;&|<>()`$#{}]", bare):
        return None
    words = shlex.split(command)
    if words[:3] != ["gh", "pr", "merge"]:
        return None
    args = words[3:]
    if args in (["--help"], ["-h"]) or (len(args) == 2 and "--disable-auto" in args):
        return "harmless"
    numbers, repo, index = [], None, 0
    while index < len(args):
        name, equals, value = args[index].partition("=")
        if name in VALUES:
            if not equals:
                index += 1
                if index == len(args):
                    return None
                value = args[index]
            if name in ("-R", "--repo"):
                repo = value
        elif args[index].isdigit():
            numbers.append(args[index])
        elif args[index] not in SWITCHES:
            return None
        index += 1
    return (numbers[0], repo) if len(numbers) == 1 else None


def check_review(number, repo, cwd):
    view = ["gh", "pr", "view", number, "--json", "number,baseRefName,headRefOid,reviews"]
    output = run(view + (["--repo", repo] if repo else []), cwd)
    if output is None:
        deny("cannot read the PR with `gh pr view`, so the review cannot be checked.")
    pr = json.loads(output)
    if pr["baseRefName"] not in PROTECTED:
        return
    head = pr["headRefOid"]
    marker = re.compile(rf"\A<!-- ai-review sha={head} verdict=(pass|fail) -->")
    verdicts = []
    for review in pr["reviews"]:
        found = marker.match(review.get("body") or "")
        if found and review.get("authorAssociation") in TRUSTED:
            verdicts.append((review.get("submittedAt") or "", found[1]))
    how = "Run the `pr-reviewer` subagent, fix its blockers, then merge again."
    if not verdicts:
        deny(f"PR #{number} has no review of commit {head[:7]}. {how}")
    if max(verdicts)[1] != "pass":
        deny(f"the review of PR #{number} at {head[:7]} found blockers. {how}")


def check_git(text, cwd):
    for found in GIT_MERGE.finditer(text):
        options, action, rest = found[1], found[2], found[3].split()
        flags = {word for word in rest if word.startswith("-")}
        names = [word for word in rest if not word.startswith("-") and word != "2"]
        if flags & {"--abort", "--quit", "--continue", "--help", "-h"}:
            continue
        if action == "pull" and len(names) < 2:  # updates the branch from its upstream
            continue
        if MOVES.search(text):
            deny(f"run `git {action}` as its own command, so the branch it changes is known.")
        if re.search(r"--(git-dir|work-tree)", options):
            deny(f"name the repository of `git {action}` with `-C <folder>`.")
        where = cwd
        for folder in re.findall(r"(?<!\S)-C[ \t]+(\S+)", options):
            where = os.path.join(where, os.path.expandvars(os.path.expanduser(folder)))
        if not os.path.isdir(where):
            deny(f"cannot find the folder of `git -C`, so the branch is unknown. Use a full path.")
        on = run(["git", "symbolic-ref", "--short", "HEAD"], where)
        if on not in PROTECTED:
            continue
        own = names == [f"origin/{on}"] if action == "merge" else names[1:] == [on]
        if not own:
            deny(f"no local merge into {on}. Open a PR and merge it with `gh pr merge`.")


def check_bash(command, cwd):
    text = re.sub(r"[\\'\"]", "", command.replace("\\\n", " "))
    if PR_MERGE.search(text):
        plain = plain_pr_merge(command)
        if plain is None:
            deny(f"this reads like a PR merge in a form the review check cannot verify. Use {FORM}. "
                 "If the words are only text, put them in a file with the Write tool.")
        if plain != "harmless":
            check_review(*plain, cwd)
        return
    if API_MERGE.search(text) and re.search(r"\b(gh|curl|wget|http)\b", text):
        deny(f"no merge through the API. Use {FORM}.")
    check_git(text, cwd)


def main():
    try:
        event = json.load(sys.stdin)
        tool = event.get("tool_name", "")
        if tool.startswith("mcp__"):
            name = tool.rsplit("__", 1)[-1].replace("_", "").replace("-", "").lower()
            if MCP_MERGE.search(name):
                deny(f"`{tool}` skips the review check. Use {FORM}.")
            return
        command = event.get("tool_input", {}).get("command", "")
        check_bash(command, event.get("cwd") or ".")
    except Exception as error:  # fail closed: a crash (exit 1) would let the merge run
        deny(f"the review check failed: {error}")


if __name__ == "__main__":
    main()
