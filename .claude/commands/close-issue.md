# Close Issue Command

Push the current branch to GitHub and close a linked issue.

## Usage
```
/close-issue <number>
```

## Purpose

Final step of the two-stage workflow. After implementation is committed locally, this command:
1. Shows a confirmation summary (commits to push + issue to close).
2. On approval, pushes to GitHub.
3. GitHub auto-closes the issue via the `closes #N` reference in the commit message.

## Instructions

### Step 1 — Gather context

Run the following in parallel:
```bash
# Commits to be pushed
git log origin/HEAD..HEAD --oneline

# Issue details
gh issue view <number> --json number,title,state,url
```

If the issue is already `CLOSED`, inform the user and stop.

### Step 2 — Confirm

Display a summary, for example:
```
Ready to push and close:

  Commits to push:
    57827df Add --config PATH CLI argument (closes #2)

  Issue to close:
    #2 — config.md selection as argument
    https://github.com/jolilius/conversation/issues/2

  GitHub will auto-close the issue when the commit is pushed
  (commit message contains "closes #2").

Proceed? (yes/no)
```

Wait for explicit confirmation before proceeding. If the user says no, stop without pushing.

### Step 3 — Verify commit linkage

Check that at least one unpushed commit message contains `closes #<number>`, `fixes #<number>`, or `resolves #<number>` (case-insensitive):
```bash
git log origin/HEAD..HEAD --format="%s %b" | grep -i "closes #<number>\|fixes #<number>\|resolves #<number>"
```

If no commit references the issue:
- Warn the user: "No commit references `closes #<number>`. GitHub will NOT auto-close the issue."
- Ask: "Do you want to amend the latest commit message to add `closes #<number>`, or push anyway without auto-close?"
- If the user wants to amend: run `git commit --amend` interactively or ask for the new message.
- If pushing without auto-close: proceed but note the user will need to close the issue manually on GitHub.

### Step 4 — Push

```bash
git push origin HEAD
```

### Step 5 — Report

Show the push result and the issue URL. Confirm: "Pushed. Issue #N will be closed automatically by GitHub."

If the push fails (e.g. the remote has diverged), report the error clearly and do NOT retry automatically.

## Rules
- Always confirm before pushing — never push silently.
- Never force-push (`--force`) unless the user explicitly requests it.
- Only push; do not merge, rebase, or create a pull request unless asked.
- Do not close the issue via `gh issue close` — rely on the commit message keyword so the closure is linked to the commit in GitHub's UI.

## Example
```
/close-issue 2
```
