#!/bin/bash
# PreToolUse hook for Bash: blocks `git push` that targets main or master.
# Blocks when the command names the branch (`git push origin main`, `HEAD:main`)
# or when it names no branch and the current branch is main or master.
input=$(cat)

command=$(jq -er '.tool_input.command // ""' <<<"$input") || { echo "Blocked: can't read hook input" >&2; exit 2; }
cwd=$(jq -er '.cwd // "."' <<<"$input") || cwd=.

# Not a push: no decision, the normal permission flow applies.
[[ "$command" =~ (^|[;\&|[:space:]])git[[:space:]]+push([[:space:]]|$) ]] || exit 0

deny() {
  echo "Blocked: pushing to main/master is not allowed. Push a feature branch and open a PR." >&2
  exit 2
}

# Only the push itself counts, not what follows it (`&& gh pr create --base main`).
args=${command#*git push}
args=${args%%[;&|$'\n']*}

# Branch named in the push.
[[ "$args " =~ ([[:space:]:]|refs/heads/)(main|master)[[:space:]] ]] && deny

# No branch named (`git push`, `git push origin`): the current branch decides.
positional=0
for word in $args; do
  [[ "$word" == -* ]] || positional=$((positional + 1))
done
if (( positional <= 1 )); then
  branch=$(git -C "$cwd" symbolic-ref --short HEAD 2>/dev/null)
  [[ "$branch" == main || "$branch" == master ]] && deny
fi

exit 0
