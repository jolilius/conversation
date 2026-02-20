# Feature Command

Capture a feature request as a GitHub issue. Does NOT start design or implementation.

## Usage
```
/feature [title] [description]
```

## Purpose

This is **Stage 1** of the two-stage workflow:
- **Stage 1 (Capture)**: `/feature` — log the idea as a GitHub issue, stop.
- **Stage 2 (Implement)**: `/implement` — pick an issue and run it through the spec workflow.

## Instructions

1. **Gather information**
   - If `title` was not provided as an argument, ask the user: "What is the feature title?"
   - If a description was not provided, ask: "Briefly describe the feature and the problem it solves."

2. **Create the GitHub issue**
   ```bash
   gh issue create \
     --title "<title>" \
     --body "<description>" \
     --label "enhancement"
   ```
   If the "enhancement" label does not exist in the repo, omit `--label` and note this to the user.

3. **Report back**
   - Show the issue URL and number.
   - Confirm: "Feature logged as GitHub issue #N. Use `/implement <N>` when you're ready to design and build it."

4. **Stop** — do NOT proceed to spec-create, requirements, design, or any implementation step.

## Rules
- One feature per invocation.
- Do not start any spec or design workflow.
- If the `gh` CLI is not authenticated or the remote is not GitHub, report the error clearly.

## Example
```
/feature "Config file hot-reload" "Automatically reload config.md without restarting the script"
```
