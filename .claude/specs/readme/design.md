# Design: readme

## Overview

Create a single `README.md` file in the project root. The file is pure Markdown — no code changes to `conversation.py`, `pyproject.toml`, or any other source file. All content is derived from existing source files and documentation.

## Steering Document Alignment

### Technical Standards (tech.md)

No `tech.md` exists in this repository. No technical standards file to comply with.

### Project Structure (structure.md)

No `structure.md` exists in this repository. All implementation code lives in `conversation.py`. This design complies — only `README.md` is created (a new documentation file in the project root).

## Code Reuse Analysis

### Existing Sources to Draw From

| Source | What it provides |
|---|---|
| `conversation.py` — argparse block (lines 160–175) | Canonical CLI argument names, metavars, help strings, defaults |
| `conversation.py` — `load_config()` (lines 96–121) | Config file format: frontmatter parsing, section-heading key derivation |
| `conversation.py` — `Logger.__init__` (lines 18–43) | Log directory name (`logs/`), filename pattern |
| `config.md` | Example frontmatter keys and section headings for illustration |
| `CLAUDE.md` | `uv sync` / `uv run python conversation.py` commands |

### Integration Points

None — README is a standalone documentation file with no runtime integration.

## Architecture

The README has five sections mapping directly to the five requirements. No runtime components, data flows, or service dependencies exist — this is a static documentation file, so a component diagram is not applicable.

```
README.md
├── # conversation          (project overview — Req 1)
├── ## Prerequisites & Installation  (Req 2)
├── ## Configuration        (Req 3)
├── ## Usage                (Req 4)
└── ## Logs                 (Req 5)
```

## Components and Interfaces

**Component: `README.md`**

- **Purpose:** User-facing documentation; the primary entry point for any developer visiting the GitHub repository.
- **Interfaces:** None — static Markdown file consumed by GitHub's Markdown renderer and any local Markdown viewer.
- **Dependencies:** None at runtime. Content is sourced from `conversation.py`, `config.md`, and `CLAUDE.md` at authoring time.
- **Reuses:** Exact commands and argument definitions from `conversation.py`'s argparse block; log path/pattern from `Logger.__init__`; key derivation description from `load_config()`.

## Section-by-Section Design

### 1. Project Overview (Req 1)

A one-paragraph introduction (2–3 sentences) immediately under the `# conversation` heading. No badges, no sub-headings.

> `conversation` simulates a back-and-forth dialogue between two AI agents using local [Ollama](https://ollama.com) models. Each agent has its own system prompt and model; the output of one becomes the input of the next. Conversations are logged to Markdown files in the `logs/` directory.

### 2. Prerequisites & Installation (Req 2)

Bulleted prerequisite list, a callout about required runtime state, then a single code block:

**Prerequisites:**

- [Ollama](https://ollama.com) installed and running
- At least one model pulled (e.g. `ollama pull llama3.2`)
- Python ≥ 3.14
- `uv`

> **Note:** Ollama must be running and the configured model must be pulled before invoking the script. If Ollama is unreachable or the model is missing, the script will exit with an error from the `ollama` Python library.

**Install dependencies:**

```bash
uv sync
```

### 3. Configuration (Req 3)

Prose paragraph explicitly naming the two distinct mechanisms, followed by a reference table for frontmatter keys, followed by a note on section headings, followed by a multi-config note.

**Two mechanisms:**

> `config.md` uses two distinct mechanisms: YAML frontmatter (between `---` delimiters) for simple scalar values, and `##`-headed Markdown sections whose headings are converted to config keys (lowercased, spaces replaced with underscores).

**Frontmatter keys table:**

| Key | Description |
|---|---|
| `agent1_name` | Display name for agent 1 |
| `agent1_model` | Ollama model tag for agent 1 (e.g. `llama3.2`) |
| `agent2_name` | Display name for agent 2 |
| `agent2_model` | Ollama model tag for agent 2 |
| `opening_message` | First message sent to agent 1 to start the conversation |
| `max_turns` | Number of back-and-forth turns to run |

**Section headings note:** `## Agent 1 System Prompt` and `## Agent 2 System Prompt` are Markdown section headings whose text is converted to config keys (`agent_1_system_prompt`, `agent_2_system_prompt`). These are not YAML frontmatter fields.

**Multi-config note:** Multiple config files can coexist; select one at runtime with `--config PATH`.

### 4. Usage & CLI Reference (Req 4)

Basic run command, then a CLI arguments table, then at least two examples.

**Basic command:**

```bash
uv run python conversation.py
```

**CLI arguments table:**

| Argument | Description | Default |
|---|---|---|
| `--config PATH` | Path to the config file | `config.md` |
| `--max-turns N` | Override the `max_turns` value in the config; has no independent default | — |
| `--silent` | Suppress all terminal output; log file is still written | off |

**Examples:**

```bash
# Run with the default config
uv run python conversation.py

# Run a quick 2-turn test without editing the config
uv run python conversation.py --max-turns 2

# Run silently with a custom config
uv run python conversation.py --config debate.md --silent
```

### 5. Logs (Req 5)

Short paragraph: conversations are logged to `logs/` as `conversation_YYYYMMDD_HHMMSS.md`. `--silent` suppresses terminal output but the log file is still written.

## Data Models

None — static Markdown file.

## Error Handling

None — static Markdown file.

## Testing Strategy

This is a documentation-only deliverable; no automated tests apply.

**Manual verification steps (against acceptance criteria):**

1. Open the rendered README in GitHub's Markdown preview and confirm all five sections are present and render correctly.
2. Copy each command from the README into a terminal and confirm it runs without error against the current codebase (Reliability NFR).
3. Count prose words (excluding code blocks and command examples) and confirm the total does not exceed 600 (Usability NFR).
4. Confirm no credentials, API keys, or secrets appear anywhere in the file (Security NFR).

## File Change Summary

| File | Change |
|---|---|
| `README.md` | Create (new file in project root) |
