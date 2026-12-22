#!/usr/bin/env python3
"""Run: python3 settings/hooks/test_require_review.py"""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).with_name("require-review.py")
HEAD = "a" * 40


def review(verdict, sha=HEAD, who="OWNER", at="2026-01-01"):
    return {"body": f"<!-- ai-review sha={sha} verdict={verdict} -->",
            "authorAssociation": who, "submittedAt": at}


class RequireReview(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.root = Path(self.dir.name)
        subprocess.run(["git", "init", "-qb", "main", self.dir.name], check=True)

    def hook(self, command, reviews=(), base="main", tool="Bash"):
        gh = self.root / "gh"
        pr = {"number": 7, "baseRefName": base, "headRefOid": HEAD, "reviews": list(reviews)}
        gh.write_text(f"#!/bin/sh\ncat <<'JSON'\n{json.dumps(pr)}\nJSON\n")
        gh.chmod(0o755)
        event = {"tool_name": tool, "tool_input": {"command": command}, "cwd": self.dir.name}
        env = {**os.environ, "PATH": f"{self.dir.name}:{os.environ['PATH']}"}
        return subprocess.run(["python3", str(HOOK)], input=json.dumps(event),
                              capture_output=True, text=True, env=env).returncode

    def on(self, branch):
        subprocess.run(["git", "-C", self.dir.name, "symbolic-ref", "HEAD",
                        f"refs/heads/{branch}"], check=True)

    def check(self, code, commands, **kwargs):
        for command in commands:
            with self.subTest(command=command):
                self.assertEqual(self.hook(command, **kwargs), code)

    def test_needs_a_passing_review_of_the_head(self):
        for reviews in ([], [review("fail")], [review("pass", sha="b" * 40)],
                        [review("pass", who="NONE")],
                        [review("pass"), review("fail", at="2026-01-02")]):
            self.assertEqual(self.hook("gh pr merge 7 --squash", reviews), 2, reviews)
        self.check(2, ["g'h' pr me'r'ge 7"])
        self.check(0, ["gh pr merge 7 --squash -d", "gh pr merge 7 -s 2>&1",
                       "gh pr merge 7 -R o/r --subject 'fix: a (b) #1'"],
                   reviews=[review("pass")])
        self.check(0, ["gh pr merge 7"], base="develop")

    def test_blocks_every_other_form_of_pr_merge(self):
        self.check(2, [
            "gh pr merge", "gh pr merge --squash", "gh pr merge 7 --auto",
            "gh pr merge 7 --auto=true", "gh pr merge 7 -st title",
            "ls # note\ngh pr merge 7", "if true; then gh pr merge 7; fi",
            "env gh pr merge 7", "rtk gh pr merge 7", "timeout 5 gh pr merge 7",
            "bash -c 'gh pr merge 7'", 'echo "$(gh pr merge 7)"', "bash <<EOF\ngh pr merge 7\nEOF",
            "gh pr -R o/r merge 7", "gh --repo=o/r pr merge 7", "gh -Ro/r pr merge 7",
            "gh pr \\\nmerge 7", "cd /tmp && gh pr merge 7",
            "gh pr checkout 9 && gh pr merge 7", "GH_REPO=o/r gh pr merge 7",
            "git push && gh pr merge 7", "gh pr merge $PR",
        ], reviews=[review("pass")])

    def test_reads_quotes_like_the_shell(self):
        ok = [review("pass")]
        self.check(2, ['gh pr merge 7 -b "it\'s $(gh pr merge 8) isn\'t"',
                       'gh pr merge 7 -b "it\'s `gh pr merge 8` isn\'t"',
                       "gh pr merge 7 -b \\'$(gh pr merge 8)\\'"], reviews=ok)
        self.check(0, ['gh pr merge 7 --subject "feat: thing (#7)"', 'gh pr merge 7 -b "Closes #3"',
                       'gh pr merge 7 -b "it\'s done; really"'], reviews=ok)

    def test_reads_the_branch_of_the_repo_named_with_c(self):
        self.on("feature")
        other = self.root / "other"
        subprocess.run(["git", "init", "-qb", "main", str(other)], check=True)
        os.environ["OTHER_REPO"] = str(other)
        self.addCleanup(os.environ.pop, "OTHER_REPO")
        self.check(2, ["git -C other merge feature", 'git -C "$OTHER_REPO" merge feature',
                       "git -C $OTHER_REPO pull . feature", "git -C $UNSET/x merge feature",
                       "git -C ~/no-such-folder merge feature"])
        self.check(0, ["git merge origin/feat/checkout-page"])

    def test_blocks_merges_around_the_pr(self):
        self.check(2, [
            "gh api -X PUT repos/o/r/pulls/$PR/merge", "curl -X PUT https://x/repos/o/r/pulls/7/merge",
            "gh api repos/o/r/merges -f base=main", "git merge feature",
            "git --no-pager merge feature", "git -C . merge feature", "git merge --ff-only feature",
            "git pull . feature", "git checkout -- file && git merge x",
        ])
        self.on("feature")
        self.check(2, ["git checkout main && git merge feature"])
        for tool in ("mcp__linear__MergePullRequest", "mcp__github__merge_branch",
                     "mcp__gitlab__merge_merge_request"):
            self.assertEqual(self.hook("", tool=tool), 2, tool)

    def test_leaves_other_commands_alone(self):
        self.check(0, [
            "gh pr merge --help", "gh pr merge 7 --disable-auto", "git merge --ff-only origin/main",
            "git merge --continue", "git merge -h", "git pull", "git pull origin main",
            "git log --merges", "git merge-base main HEAD", "git log --grep merge",
            "gh pr view 7 --json mergeable",
        ])
        self.on("feature")
        self.check(0, ["git merge main", "git fetch && git merge origin/main"])
        for tool in ("mcp__linear__MergeIssueLabels",
                     "mcp__github__disable_pull_request_auto_merge"):
            self.assertEqual(self.hook("", tool=tool), 0, tool)


if __name__ == "__main__":
    unittest.main()
