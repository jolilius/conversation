# Bug Command

Capture a bug report as a GitHub issue. Does NOT start analysis or implementation.

## Usage
```
/bug [title] [description]
```

## Purpose

This is **Stage 1** of the two-stage workflow:
- **Stage 1 (Capture)**: `/bug` — log the bug as a GitHub issue, stop.
- **Stage 2 (Implement)**: `/implement` — pick an issue and run it through the bug-fix or spec workflow.

Note: this command is for *capture only*. For detailed local bug tracking with analysis and fix phases, use `/bug-create` instead.

## Instructions

1. **Gather information**
   - If `title` was not provided as an argument, ask: "What is the bug title? (brief, imperative — e.g. 'Silent mode still prints to stderr')"
   - If a description was not provided, ask for:
     - **Steps to reproduce**
     - **Expected behaviour**
     - **Actual behaviour**
   - Combine these into the issue body.

2. **Create the GitHub issue**
   ```bash
   gh issue create \
     --title "<title>" \
     --body "<description>" \
     --label "bug"
   ```
   If the "bug" label does not exist in the repo, omit `--label` and note this to the user.

3. **Report back**
   - Show the issue URL and number.
   - Confirm: "Bug logged as GitHub issue #N. Use `/implement <N>` when you're ready to fix it."

4. **Stop** — do NOT proceed to bug-create, analysis, or any fix workflow.

## Rules
- One bug per invocation.
- Do not start any bug-fix or spec workflow.
- If the `gh` CLI is not authenticated or the remote is not GitHub, report the error clearly.

## Example
```
/bug "Log file not created in silent mode" "When running with --silent, the logs/ directory is never created"
```
