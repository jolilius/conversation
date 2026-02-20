# Design Document

## Overview

The `formatted-log` feature enhances `conversation.py` by replacing bare `print()` calls with a `Logger` class that handles both formatted terminal output (ANSI colors, timestamps) and structured Markdown file output (YAML frontmatter, per-message headings). All changes are confined to `conversation.py`; no new files or third-party dependencies are introduced.

## Steering Document Alignment

### Technical Standards
No `tech.md` exists. The design follows the project's established conventions: single-file, standard library only, minimal complexity.

### Project Structure
No `structure.md` exists. The project is a single module (`conversation.py`); all new code is added there. The `logs/` output directory is created at runtime.

## Code Reuse Analysis

### Existing Components to Leverage
- **`run_conversation()`**: The four `print()` calls inside this function are the sole integration points. They will be replaced with `Logger` method calls.
- **`Agent.name`**: Already carries the speaker label; used directly by `Logger` to build headings.
- **`config` dict** (`agent1_name`, `agent2_name`, `agent1_model`, `agent2_model`): Used to populate the YAML frontmatter.
- **`yaml` import**: Already present in `conversation.py`; used to emit the YAML frontmatter block via `yaml.dump()`.

### Integration Points
- **`__main__` block**: `Logger` is instantiated here after config is loaded, then passed into `run_conversation()`.
- **Standard library**: `datetime`, `pathlib` — no new third-party dependencies.

## Architecture

The `Logger` class owns all output concerns. `run_conversation()` receives a `Logger` instance and calls its methods instead of `print()`. The rest of the script is unchanged.

```mermaid
graph TD
    A[__main__] -->|loads config| B[load_config]
    A -->|creates Logger| C[Logger.__init__]
    C -->|creates file| H[logs/conversation_YYYYMMDD_HHMMSS.md]
    C -->|prints path| G[stdout]
    A -->|creates| D[Agent 1]
    A -->|creates| E[Agent 2]
    A -->|calls| F[run_conversation + logger]
    F -->|log_turn / log_message| C
    C -->|ANSI output| G
    C -->|Markdown output| H
```

## Components and Interfaces

### `Logger`

- **Purpose:** Writes formatted output to the terminal and a Markdown log file simultaneously.

- **Interfaces:**

  ```python
  Logger(agent1: Agent, agent2: Agent, log_dir: str = "logs")
  ```
  On construction, `Logger`:
  1. Resolves the log file path: `logs/conversation_<YYYYMMDD_HHMMSS>.md` (e.g., `logs/conversation_20260220_140301.md`).
  2. Creates the `logs/` directory if it does not exist.
  3. Opens the file and writes the YAML frontmatter block (see Data Models).
  4. **Prints the log file path to stdout** (satisfying Requirement 2.6), e.g.:
     ```
     Logging to: logs/conversation_20260220_140301.md
     ```
  5. If any file operation fails, sets `self._file = None` and prints a warning to stderr; the object continues to function for terminal output only.

  ```python
  Logger.log_header()
  ```
  Prints the conversation banner to the terminal and writes a matching `# Conversation: Agent1 <-> Agent2` heading to the log file.

  ```python
  Logger.log_turn(turn: int, turns: int)
  ```
  Prints `--- Turn N/M ---` to the terminal and writes `## Turn N` to the log file.

  ```python
  Logger.log_message(agent: Agent, color: str, message: str)
  ```
  Prints the timestamped, colored message to the terminal (see terminal format below) and writes a Markdown `###` section to the log file (plain text, no ANSI codes).

  ```python
  Logger.close()
  ```
  Flushes and closes the log file. Also prints `=== Conversation ended ===` to the terminal (replacing the current bare `print()` at line 65), satisfying the closing banner expectation.

- **Dependencies:** `datetime`, `pathlib`, `yaml` (already imported)
- **Reuses:** `Agent.name`, `Agent.model`

### Updated `run_conversation()`
- **New signature:** `run_conversation(agent1, agent2, opening_message, turns, logger: Logger)`
- **Changes:** Replace the four `print()` calls with `logger` method calls; add `logger.close()` at the end.
- **Unchanged:** Turn loop logic and agent interaction.

The `__main__` block is also updated to instantiate `Logger` and pass it to `run_conversation()`.

## Data Models

### ANSI Color Constants (module-level)

```python
CYAN   = "\033[96m"   # used for Agent 1 terminal output
YELLOW = "\033[93m"   # used for Agent 2 terminal output
BOLD   = "\033[1m"    # used for the speaker label only
RESET  = "\033[0m"
```

`BOLD` is applied to the speaker label in terminal output (see format below). It is **not** written to the log file.

### Terminal Output Format

Each agent message is printed as a single block:

```
[2026-02-20 14:03:01] **Jeeves**: Hi, my name is Jeeves...
```

Concretely, using ANSI codes:

```
{COLOR}{BOLD}[2026-02-20 14:03:01] AgentName{RESET}{COLOR}: message text{RESET}
```

- Agent 1 (`Jeeves`) uses `CYAN`.
- Agent 2 (`Wooster`) uses `YELLOW`.
- The timestamp and speaker name are bold; the message body is colored but not bold.

Turn header (no color):

```
--- Turn 1/5 ---
```

### Markdown Log File Format

Filename: `conversation_<YYYYMMDD_HHMMSS>.md` (e.g., `conversation_20260220_140301.md`)

```markdown
---
date: "2026-02-20T14:03:01"
agent1: "Jeeves (llama3.2)"
agent2: "Wooster (llama3.2)"
---

# Conversation: Jeeves <-> Wooster

## Turn 1

### Jeeves — 2026-02-20 14:03:01

Hi, my name is Jeeves. Quite the weather today...

### Wooster — 2026-02-20 14:03:05

Ah, Jeeves! Splendid to hear from you...

## Turn 2

### Jeeves — 2026-02-20 14:03:09

...
```

The frontmatter is written in `Logger.__init__` using `yaml.dump()`. Each message section is written in `Logger.log_message()`.

## Error Handling

### Error Scenarios

1. **Log directory or file cannot be created** (e.g., permission denied)
   - **Handling:** Catch `OSError` in `Logger.__init__`; set `self._file = None`; print a warning to stderr: `Warning: could not create log file ({path}): {err}. Logging disabled.`
   - **User Impact:** Terminal output continues normally; no log file is written.

2. **Log file write fails mid-conversation**
   - **Handling:** Catch `OSError` in `Logger.log_message` and `Logger.log_turn`; print a one-time warning to stderr; set `self._file = None` to suppress further attempts.
   - **User Impact:** Partial log file may exist up to the point of failure; terminal output is unaffected.

## Testing Strategy

### Unit Testing
- Instantiate `Logger` with a `tmp_path` directory; assert the `.md` file is created with correct YAML frontmatter fields (`date`, `agent1`, `agent2`).
- Call `log_message` and assert the file contains the expected `###` heading and message body.
- Assert the file contains no ANSI escape codes.
- Simulate an unwritable directory; assert `Logger` falls back gracefully without raising and `self._file is None`.

### Integration Testing
- Run `run_conversation()` with mock `Agent` objects; assert a `logs/*.md` file is created, is valid Markdown with frontmatter, and contains one `##` section per turn and one `###` section per agent message.

### End-to-End Testing
- Run `uv run python conversation.py` against a live Ollama instance; verify terminal shows colored output, the log file path is printed at startup, and a Markdown file appears in `logs/` with correct structure.
