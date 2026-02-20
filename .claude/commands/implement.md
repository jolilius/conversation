# Implement Command

Pick a GitHub issue and run it through the appropriate implementation workflow.

## Usage
```
/implement            # list open issues and prompt for selection
/implement <number>   # go straight to issue #<number>
```

You can also trigger this naturally in chat:
- "implement issue #42"
- "let's work on issue #7"
- "start implementing #15"

## Purpose

This is **Stage 2** of the two-stage workflow:
- **Stage 1 (Capture)**: `/feature` or `/bug` — log to GitHub, stop.
- **Stage 2 (Implement)**: this command — fetch issue, route to the right workflow.

## Instructions

### Step 1 — Resolve the issue

**If no issue number was given:**
```bash
gh issue list --state open --limit 30
```
Display the results (number, title, labels) and ask: "Which issue would you like to implement?"
Accept either a number or a title fragment.

**If an issue number was given** (or selected above):
```bash
gh issue view <number> --json number,title,body,labels
```

### Step 2 — Determine the workflow

Check the issue's labels:

| Label | Workflow |
|---|---|
| `enhancement`, `feature`, or no label | **spec-create** — full Requirements → Design → Tasks flow |
| `bug` | **bug-create** — Report → Analysis → Fix → Verify flow |

When in doubt about the label, ask the user which workflow they prefer.

### Step 3 — Kick off the workflow

**For features (spec-create):**

Derive a kebab-case spec name from the issue title (e.g. "Config hot-reload" → `config-hot-reload`).

Then invoke the spec-create workflow, pre-populating the feature name and description from the issue:
- Feature name: the kebab-case slug
- Description: the issue title + body

Tell the user: "Starting spec-create for issue #N: '<title>'. Spec name: `<slug>`." Then proceed exactly as the `/spec-create` command does from Phase 1 (Requirements), referencing GitHub issue #N in the requirements document introduction.

**For bugs (bug-create):**

Derive a kebab-case bug name from the issue title (e.g. "Log file not created" → `log-file-not-created`).

Then invoke the bug workflow, pre-populating from the issue:
- Bug name: the kebab-case slug
- Description: the issue title + body

Tell the user: "Starting bug-fix workflow for issue #N: '<title>'. Bug name: `<slug>`." Then proceed exactly as the `/bug-create` command does from the Report phase, referencing GitHub issue #N in the report.

### Step 4 — Link the issue

In the first document created (requirements.md or report.md), include a reference to the GitHub issue:
```
**GitHub Issue:** #<number> — <title>
**Issue URL:** <url>
```

### Step 5 — Commit message must reference the issue

When committing the implementation (at the end of each workflow), the commit message MUST include `closes #<number>` in the body so that GitHub auto-closes the issue on push. Example:

```
Add --config PATH CLI argument (closes #2)

Wires the existing load_config(path) parameter to a new argparse
argument so users can select any config file at runtime.

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>
```

### Step 6 — Prompt to close

After the final commit, tell the user:
```
Implementation committed. Run `/close-issue <N>` to push to GitHub and close the issue.
```

## Rules
- One issue per invocation.
- Always fetch the latest issue state with `gh issue view` before starting.
- Follow the chosen workflow's rules exactly (approval gates, validation, etc.).
- Always include `closes #N` in the commit message body — never omit it.
- Do not push automatically — the user triggers `/close-issue` when ready.

## Examples
```
/implement              # list issues, user picks one
/implement 42           # go straight to issue #42
implement issue #7      # natural language, same effect
```
