# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

This project uses `uv` for dependency management.

- **Install dependencies**: `uv sync`
- **Run the script**: `uv run python conversation.py`

## Architecture

`conversation.py` is the entire codebase — a single-file script that simulates a conversation between two AI agents using local Ollama models.

- **`load_config()`**: Parses `config.md`, which uses YAML frontmatter for simple values and `##`-headed markdown sections for prompts. Section headings are lowercased and spaces replaced with underscores to form config keys (e.g. `## Agent 1 System Prompt` → `agent1_system_prompt`).
- **`Agent`**: Wraps an Ollama model with a persistent message history (system prompt + chat history). Each `respond()` call appends the user message, queries Ollama, appends the reply, and returns it.
- **`run_conversation()`**: Drives a back-and-forth loop where `agent1` responds first each turn, then passes its reply to `agent2`, which passes its reply back as the next turn's input.

**Configuration**: Edit `config.md` to change agent names, models, system prompts, the opening message, and turn count. No code changes needed.

**Dependency**: Requires a running [Ollama](https://ollama.com) instance with the configured models pulled (default: `llama3.2`).

## Workflow

Development follows a **two-stage workflow**:

### Stage 1 — Capture
Log the idea to GitHub before doing any design or implementation.

| Command | Use for |
|---|---|
| `/feature <title>` | New capability or improvement |
| `/bug <title>` | Broken existing behaviour |

Both commands create a GitHub issue and stop. No design work happens at this stage.

### Stage 2 — Implement
Pick a GitHub issue and run it through the appropriate workflow.

| Command | Effect |
|---|---|
| `/implement` | List open issues, user picks one |
| `/implement <N>` | Go straight to issue #N |
| "implement issue #N" | Natural language, same effect |

`/implement` routes automatically by label:
- `enhancement` / `feature` / no label → **spec-create** (Requirements → Design → Tasks → Execution)
- `bug` → **bug-create** (Report → Analysis → Fix → Verify)

Validate each spec/design/tasks document with the appropriate validator agent before presenting it to the user for approval.

Always include `closes #N` in the commit message body so GitHub links the commit to the issue.

### Stage 3 — Close
After implementation is committed locally, push and close the issue.

| Command | Effect |
|---|---|
| `/close-issue <N>` | Confirm → push → GitHub auto-closes issue via `closes #N` in commit |

Always confirm before pushing. Never force-push.

### Commits
Files are auto-staged on every Write/Edit via a PostToolUse hook. After completing a task or feature, commit staged changes with a descriptive message (`git commit` only — no push unless asked).
