# Implementation Plan

## Task Overview

Modify `conversation.py` to add a `Logger` class and update `run_conversation()` and the `__main__` block to use it. Four existing `print()` calls are replaced with `Logger` method calls. No new files or third-party dependencies are introduced.

## Steering Document Compliance

No `structure.md` or `tech.md` exists. Tasks follow the project convention of a single-file module using only the Python standard library.

## Atomic Task Requirements

Each task must meet these criteria for optimal agent execution:
- **File Scope**: Touches 1 file only (`conversation.py` or `tests/test_logger.py`)
- **Time Boxing**: Completable in 15–30 minutes
- **Single Purpose**: One testable outcome per task
- **Specific Files**: Exact file named in each task
- **Agent-Friendly**: Clear input/output with minimal context switching

## Task Format Guidelines

- Use checkbox format: `- [ ] Task number. Task description`
- **Specify files**: Always include exact file paths to create/modify
- **Include implementation details** as bullet points
- Reference requirements using: `_Requirements: X.Y, Z.A_`
- Reference existing code to leverage using: `_Leverage: path/to/file_`
- Focus only on coding tasks

## Tasks

- [x] 1. Add imports and ANSI color constants to `conversation.py`
  - Add to the import block at the top of the file:
    ```python
    from datetime import datetime
    from pathlib import Path
    ```
  - Add module-level constants immediately after the imports:
    ```python
    CYAN   = "\033[96m"
    YELLOW = "\033[93m"
    BOLD   = "\033[1m"
    RESET  = "\033[0m"
    ```
  - No other changes in this task
  - **File:** `conversation.py`
  - _Requirements: 3.1, 3.2_

- [x] 2. Add `Logger.__init__` to `conversation.py`
  - Define the `Logger` class with:
    ```python
    def __init__(self, agent1: Agent, agent2: Agent, log_dir: str = "logs"):
    ```
  - In `__init__`:
    - Compute timestamp with `datetime.now()` and format filename as `conversation_<YYYYMMDD_HHMMSS>.md` (e.g., `conversation_20260220_140301.md`)
    - Store `self._agent1_label = f"{agent1.name} ({agent1.model})"` and equivalent for agent2
    - Resolve log path: `self._path = Path(log_dir) / filename`
    - Create the log directory: `Path(log_dir).mkdir(parents=True, exist_ok=True)`
    - Open the file: `self._file = open(self._path, "w", encoding="utf-8")`
    - Write YAML frontmatter using `yaml.dump()` with `default_flow_style=False`, wrapped in `---` delimiters:
      ```python
      frontmatter = yaml.dump({
          "date": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
          "agent1": self._agent1_label,
          "agent2": self._agent2_label,
      }, default_flow_style=False)
      self._file.write(f"---\n{frontmatter}---\n\n")
      ```
    - Print the log path to stdout: `print(f"Logging to: {self._path}")`
    - Wrap all file operations in `try/except OSError`: on failure set `self._file = None` and print to stderr: `f"Warning: could not create log file ({self._path}): {err}. Logging disabled."`
  - **File:** `conversation.py`
  - _Requirements: 2.1, 2.2, 2.5, 2.6_
  - _Leverage: `conversation.py` (existing `yaml` import, `Agent.name`, `Agent.model`)_

- [x] 3. Add `Logger.log_header()` method to `conversation.py`
  - Signature: `def log_header(self):`
  - Terminal output: `print(f"\n=== Conversation: {self._agent1_label} <-> {self._agent2_label} ===\n")`
  - File output: write `f"# Conversation: {self._agent1_label} <-> {self._agent2_label}\n\n"` to `self._file`
  - Guard file write with `if self._file:` and `try/except OSError`; on `OSError` set `self._file = None` and print a warning to stderr
  - **File:** `conversation.py`
  - _Leverage: `conversation.py` (`self._agent1_label`, `self._agent2_label` set in `__init__`)_

- [x] 4. Add `Logger.log_turn()` and `Logger.close()` methods to `conversation.py`
  - `log_turn(self, turn: int, turns: int)`:
    - Terminal: `print(f"--- Turn {turn}/{turns} ---")`
    - File: write `f"\n## Turn {turn}\n"` to `self._file`
    - Guard file write with `if self._file:` and `try/except OSError`; on error set `self._file = None`, print stderr warning
  - `close(self)`:
    - Terminal: `print("\n=== Conversation ended ===")`
    - File: if `self._file` is not `None`, flush and close it
  - **File:** `conversation.py`
  - _Requirements: 1.3, 2.7_

- [x] 5. Add `Logger.log_message()` method to `conversation.py`
  - Signature: `def log_message(self, agent: Agent, color: str, message: str):`
  - Compute timestamp: `ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")`
  - Terminal output (with ANSI codes):
    ```python
    print(f"{color}{BOLD}[{ts}] {agent.name}{RESET}{color}: {message}{RESET}\n")
    ```
    Note: `BOLD` is reset after `agent.name` so the message body is colored but **not** bold.
  - File output (no ANSI codes):
    ```python
    self._file.write(f"### {agent.name} — {ts}\n\n{message}\n\n")
    ```
  - Guard file write with `if self._file:` and `try/except OSError`; on error set `self._file = None`, print a one-time stderr warning
  - **File:** `conversation.py`
  - _Requirements: 1.1, 1.2, 2.3, 2.4, 3.1, 3.2_
  - _Leverage: `conversation.py` (`Agent.name`, module-level `BOLD`, `RESET` constants from Task 1)_

- [x] 6. Update `run_conversation()` signature and body in `conversation.py`
  - Add `logger: Logger` as the final parameter to `run_conversation()`
  - Replace the four existing `print()` calls:
    - `print(f"\n=== Conversation: ...")` → `logger.log_header()`
    - `print(f"--- Turn {turn} ---")` → `logger.log_turn(turn, turns)`
    - `print(f"[{agent1.name}]: {reply1}\n")` → `logger.log_message(agent1, CYAN, reply1)`
    - `print(f"[{agent2.name}]: {reply2}\n")` → `logger.log_message(agent2, YELLOW, reply2)`
    - `print("=== Conversation ended ===")` → `logger.close()`
  - Rename parameter `turns` (currently named `turns` — verify in source; it is `turns` in `run_conversation(agent1, agent2, opening_message, turns)`) so it can also be passed to `logger.log_turn(turn, turns)`
  - **File:** `conversation.py`
  - _Requirements: 1.1, 1.2, 1.3, 2.3, 2.4_
  - _Leverage: `conversation.py` (existing turn loop logic is unchanged)_

- [x] 7. Update `__main__` block in `conversation.py` to instantiate `Logger` and pass it to `run_conversation()`
  - After creating `agent1` and `agent2`, add:
    ```python
    logger = Logger(agent1, agent2)
    ```
  - Add `logger=logger` (or positional) to the `run_conversation(...)` call
  - **File:** `conversation.py`
  - _Requirements: 2.1, 2.5, 2.6_
  - _Leverage: `conversation.py` (`agent1`, `agent2` already available at this point)_

- [x] 8. Write unit tests for `Logger` in `tests/test_logger.py`
  - Create `tests/test_logger.py` (new file)
  - Test 1 — frontmatter: instantiate `Logger` with a `tmp_path` dir; assert the `.md` file exists and its contents start with `---` and include `date:`, `agent1:`, `agent2:` keys
  - Test 2 — `log_message` file output: call `log_message(agent, CYAN, "hello")`; call `close()`; assert file contains `### AgentName —` and `hello` and does **not** contain `\033[`
  - Test 3 — graceful degradation: pass a non-writable directory path; assert `Logger.__init__` does not raise and `logger._file is None`
  - Use `unittest` or `pytest` (whichever is already configured; check `pyproject.toml`)
  - **File:** `tests/test_logger.py`
  - _Requirements: NFR Reliability_
  - _Leverage: `conversation.py` (`Logger`, `Agent`, `CYAN`)_
