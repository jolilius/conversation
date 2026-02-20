# Requirements: readme

**GitHub Issue:** #3 — README
**Issue URL:** https://github.com/jolilius/conversation/issues/3

## Introduction

Add a `README.md` to the project root so that anyone visiting the repository understands what the project does, how to install it, how to configure it, and how to run it — including all current CLI options.

## Alignment with Product Vision

`conversation.py` is a developer tool for local AI conversation simulation. A README is the standard entry point for any open-source project on GitHub. Without one, a new visitor has no context and must read the source code to understand even basic usage.

## Requirements

### Requirement 1: Project overview

**User Story:** As a developer discovering this project on GitHub, I want a brief description at the top of the README so that I can immediately understand what the tool does and whether it is relevant to me.

#### Acceptance Criteria

- WHEN the README is opened THEN it SHALL begin with a short (1–3 sentence) description of what the project does.
- WHEN the README is read THEN it SHALL make clear that the project simulates a back-and-forth conversation between two AI agents using local Ollama models.

### Requirement 2: Prerequisites and installation

**User Story:** As a developer who wants to try the tool, I want clear installation instructions so that I can get it running without reading the source code.

#### Acceptance Criteria

- WHEN the README is read THEN it SHALL list all prerequisites: a running Ollama instance, at least one pulled model, Python ≥ 3.14, and `uv`.
- WHEN the README is read THEN it SHALL provide the exact command to install dependencies (`uv sync`).
- WHEN the README references Ollama THEN it SHALL include a link to https://ollama.com.
- WHEN the README is read THEN it SHALL state that Ollama must be running before invoking the script and that the configured model must be pulled, so that users understand what error conditions to expect if either prerequisite is missing.

### Requirement 3: Configuration

**User Story:** As a user who wants to customise the conversation, I want the README to explain the config file format so that I can create my own configs without guessing the structure.

#### Acceptance Criteria

- WHEN the README is read THEN it SHALL explain that `config.md` uses two distinct mechanisms: YAML frontmatter (between `---` delimiters) for simple scalar values, and `##`-headed Markdown sections whose headings are converted to config keys (lowercased, spaces replaced with underscores).
- WHEN the README is read THEN it SHALL list the YAML frontmatter keys (`agent1_name`, `agent1_model`, `agent2_name`, `agent2_model`, `opening_message`, `max_turns`) and describe each briefly.
- WHEN the README is read THEN it SHALL explain that `## Agent 1 System Prompt` and `## Agent 2 System Prompt` are section headings that supply the system prompts (not frontmatter keys), so that a reader can distinguish between the two config mechanisms.
- WHEN the README is read THEN it SHALL note that multiple config files can be used and selected via `--config`.

### Requirement 4: Usage and CLI reference

**User Story:** As a user ready to run the tool, I want a usage section with all available CLI arguments so that I know how to invoke the script.

#### Acceptance Criteria

- WHEN the README is read THEN it SHALL show the basic run command (`uv run python conversation.py`).
- WHEN the README is read THEN it SHALL document all three CLI arguments: `--config PATH` (default: `config.md`), `--max-turns N` (overrides the `max_turns` value in the config file; has no independent default), and `--silent` (suppresses terminal output), including the purpose of each.
- WHEN the README is read THEN it SHALL include at least two usage examples showing different combinations of flags.

### Requirement 5: Log files

**User Story:** As a user who has run the tool, I want the README to mention where logs are written so that I can find the conversation output.

#### Acceptance Criteria

- WHEN the README is read THEN it SHALL state that conversations are logged to the `logs/` directory as timestamped Markdown files.
- WHEN the README is read THEN it SHALL note that `--silent` suppresses terminal output but the log file is still written.

## Non-Functional Requirements

### Performance

- N/A — this is a documentation file.

### Security

- The README SHALL NOT include any credentials, API keys, or secrets.

### Reliability

- All commands shown in the README SHALL be accurate and runnable against the current codebase.

### Usability

- The README SHALL use standard GitHub Markdown (headings, code blocks, inline code).
- The README SHALL be concise — prose content (excluding code blocks and command examples) SHALL NOT exceed 600 words.

## Out of Scope

- A contribution guide or `CONTRIBUTING.md`.
- A changelog or version history.
- Badges (CI status, PyPI version, etc.).
- Documentation of the `.claude/` workflow tooling.
