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

    def test_blocks(self):
        merge = "gh pr merge 7 --squash"
        for reviews in ([], [review("fail")], [review("pass", sha="b" * 40)],
                        [review("pass", who="NONE")],
                        [review("pass"), review("fail", at="2026-01-02")]):
            self.assertEqual(self.hook(merge, reviews), 2, reviews)
        ok = [review("pass")]
        for command in ("gh pr merge 7 --auto", "git push && gh pr merge 7",
                        "git merge feature", "git checkout main && git merge feature",
                        "gh api -X PUT repos/o/r/pulls/7/merge"):
            self.assertEqual(self.hook(command, ok), 2, command)
        self.assertEqual(self.hook("", tool="mcp__linear__MergePullRequest"), 2)

    def test_allows(self):
        self.assertEqual(self.hook("gh pr merge 7 --squash -d", [review("pass")]), 0)
        self.assertEqual(self.hook("gh pr merge", base="develop"), 0)
        for command in ("git merge --ff-only origin/main", "git checkout feat && git merge main",
                        "git log --merges", 'git commit -m "docs: gh pr merge"',
                        "cat <<'EOF'\ngh pr merge 7\nEOF"):
            self.assertEqual(self.hook(command), 0, command)


if __name__ == "__main__":
    unittest.main()
