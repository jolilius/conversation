# Requirements: config-file-selection

**GitHub Issue:** #2 — config.md selection as argument
**Issue URL:** https://github.com/jolilius/conversation/issues/2

## Introduction

Allow the user to specify which config file to load via a `--config` CLI argument. Currently `conversation.py` always loads `config.md` from the working directory. This feature enables switching between different configurations (different personalities, models, or simpler test setups) without editing files.

**Assumption:** `argparse` is already imported and in use in `conversation.py` (added by the `terminal-output` spec). `load_config(path: str = "config.md")` already accepts a path argument. This feature is purely a matter of wiring up a new argparse flag.

## Alignment with Product Vision

`conversation.py` is a developer tool for local AI conversation simulation. Supporting multiple named config files directly serves experimentation and testing — two core use cases for the tool's audience. The change is confined to `conversation.py`; no new files or dependencies are needed.

## Requirements

### Requirement 1: `--config` CLI argument

**User Story:** As a user running the conversation script, I want to pass `--config <path>` on the command line so that I can switch between different config files without modifying the default `config.md`.

#### Acceptance Criteria

- WHEN the user runs `conversation.py --config <path>` THEN the script SHALL load the config file at `<path>` instead of `config.md`.
- WHEN `--config` is omitted THEN the script SHALL load `config.md` from the working directory, identical to today's behaviour.
- WHEN `--config <path>` is supplied and the file does not exist THEN the script SHALL raise a `FileNotFoundError` (propagated from `open()` inside `load_config`), Python SHALL print a traceback to stderr, and the process SHALL exit with a non-zero exit code — no additional error handling is required.
- WHEN `--config <path>` is supplied and the file exists but does not begin with YAML frontmatter (`---`) THEN the script SHALL raise a `ValueError` with the existing message from `load_config`, Python SHALL print a traceback to stderr, and the process SHALL exit with a non-zero exit code.
- WHEN `--help` is displayed THEN the `--config` flag SHALL appear with a description indicating its purpose and that it defaults to `config.md`.

### Requirement 2: Path resolution

**User Story:** As a user, I want to be able to pass both relative and absolute paths to `--config` so that I am not forced to place config files in the working directory and can organise them freely.

#### Acceptance Criteria

- WHEN `--config` is given a relative path (e.g. `configs/test.md`) THEN the script SHALL resolve it relative to the current working directory.
- WHEN `--config` is given an absolute path THEN the script SHALL use it as-is.
- WHEN `--config` is given a path with a filename other than `config.md` THEN the script SHALL accept it without error (no filename restriction).

## Non-Functional Requirements

### Performance

- Loading a different config file SHALL NOT introduce any additional startup delay beyond the file I/O already performed by `load_config`.

### Security

- The script reads local files only; no network access is involved. The existing `load_config` validation (YAML frontmatter check) applies regardless of which file is loaded.

### Reliability

- The existing error paths in `load_config` (`ValueError` for missing frontmatter, `FileNotFoundError` for missing file) apply unchanged when `--config` is used.

### Usability

- The argument name SHALL be `--config` (not `--config-file` or `--cfg`) for brevity and clarity.
- The default value (`config.md`) SHALL be shown in `--help` output so users know what is loaded when the flag is omitted.

## Out of Scope

- Searching for config files in multiple locations (e.g. `~/.config/conversation/`).
- Config file validation beyond what `load_config` already performs.
- Multiple `--config` flags in a single invocation.
- Changes to `config.md` format or content.
