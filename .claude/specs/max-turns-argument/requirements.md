# Requirements: max-turns-argument

**GitHub Issue:** #1 — max_turns argument
**Issue URL:** https://github.com/jolilius/conversation/issues/1

## Introduction

Allow the user to override the `max_turns` value from `config.md` via a `--max-turns <N>` CLI argument. Currently the turn count is fixed in the config file and cannot be changed without editing it. This feature enables quick experimentation and shorter test runs from the command line.

**Assumption:** `argparse` is already in use in `conversation.py` with `--silent` and `--config` arguments. `run_conversation()` already accepts a `turns: int` parameter. This feature wires up a new CLI flag to override the `config["max_turns"]` value passed to `run_conversation()`.

## Alignment with Product Vision

`conversation.py` is a developer tool for local AI conversation simulation. Being able to set the turn count on the command line directly serves the two explicit use cases from the issue: experimentation (try a different number of turns without touching the config) and faster testing (run fewer turns from the CLI without a separate test config file).

## Requirements

### Requirement 1: `--max-turns` CLI argument

**User Story:** As a user running the conversation script, I want to pass `--max-turns <N>` on the command line so that I can override the turn count from `config.md` without editing the file.

#### Acceptance Criteria

- WHEN the user runs `conversation.py --max-turns <N>` THEN the conversation SHALL run for exactly `N` turns, regardless of the `max_turns` value in `config.md`.
- WHEN `--max-turns` is omitted THEN the conversation SHALL run for the number of turns specified by `max_turns` in `config.md`, identical to today's behaviour.
- WHEN `--max-turns 0` is passed THEN the conversation SHALL run for 0 turns (no agent exchanges occur) and exit normally.
- WHEN `--max-turns <N>` is passed with a non-integer value (e.g. `--max-turns 2.5` or `--max-turns foo`) THEN `argparse` SHALL reject the input with a usage error on stderr and exit with a non-zero exit code.
- WHEN `--max-turns <N>` is passed with a negative integer THEN the script SHALL accept the value and pass it to `run_conversation()`; the existing loop `range(1, turns + 1)` will produce zero iterations, so no turns run — this is acceptable behaviour with no additional validation required.
- WHEN `--help` is displayed THEN `--max-turns N` SHALL appear with a description indicating it overrides the config value.

### Requirement 2: Config value remains the default

**User Story:** As a user who has set `max_turns` in `config.md`, I want the CLI flag to be purely optional so that my existing config-based workflow is unaffected.

#### Acceptance Criteria

- WHEN `--max-turns` is omitted THEN `config["max_turns"]` SHALL be used exactly as it is today — no fallback value is hardcoded in the script.
- WHEN both `--max-turns` and `max_turns` in `config.md` are present THEN the CLI argument SHALL take precedence.

## Non-Functional Requirements

### Performance

- The CLI argument adds no overhead beyond a single integer parse by `argparse`.

### Security

- `N` is parsed as a Python `int` by `argparse`; no shell injection or unsafe eval is involved.

### Reliability

- Invalid values (non-integer) are caught by `argparse` before any config is loaded or agents are created, giving a clean early exit.

### Usability

- The argument name SHALL be `--max-turns` (hyphenated, matching CLI conventions) not `--max_turns` (underscored).
- The metavar SHALL be `N` so `--help` reads `--max-turns N`.
- The default SHALL be `None` (not a hardcoded integer) so that omitting the flag falls through to `config["max_turns"]` rather than silently overriding it with a fixed number.

## Out of Scope

- Validating that `max_turns` in `config.md` is a positive integer.
- A `--min-turns` or other turn-range arguments.
- Changes to `run_conversation()`, `Agent`, or `Logger` logic.
- The pre-existing error condition where `max_turns` is absent from `config.md` and `--max-turns` is also omitted (a `KeyError` would result — this is not introduced by this feature).
