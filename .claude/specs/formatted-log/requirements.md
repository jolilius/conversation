# Requirements Document

## Introduction

The conversation script currently outputs agent messages using plain print statements with minimal formatting — no timestamps, no color differentiation, and no persistent log file. The `formatted-log` feature adds structured, readable terminal output and automatically saves each conversation to a timestamped Markdown file, making conversations easy to review, process with tools like pandoc, and integrate into a knowledge management system.

## Alignment with Product Vision

This feature improves the developer experience of the conversation simulation tool by making output more readable and auditable, without changing the core agent-conversation logic.

## Requirements

### Requirement 1

**User Story:** As a developer running the conversation script, I want each agent's message to display with a timestamp and clearly labeled speaker name, so that I can easily follow the flow and timing of the dialogue.

#### Acceptance Criteria

1. WHEN a turn is printed THEN each agent message SHALL include an ISO-8601 timestamp (e.g., `[2026-02-20 14:03:01]`) prefixed before the speaker label.
2. WHEN a turn is printed THEN the speaker label SHALL be visually distinct from the message body (e.g., bold or separated by a colon).
3. WHEN a turn header is printed THEN it SHALL clearly indicate the turn number.

### Requirement 2

**User Story:** As a developer running the conversation script, I want the conversation to be saved to a log file formatted in Markdown, so that I can process it with formatting tools like pandoc and integrate it into my knowledge management system.

#### Acceptance Criteria

1. WHEN the conversation starts THEN the script SHALL create a Markdown file named `conversation_<YYYYMMDD_HHMMSS>.md` in a `logs/` directory.
2. WHEN the log file is created THEN it SHALL begin with a YAML frontmatter block containing at minimum the `date`, `agent1`, and `agent2` fields.
3. WHEN each agent message is written to the log THEN it SHALL be formatted as a Markdown section with the speaker name as a heading and the timestamp in the heading or a subline.
4. WHEN each agent message is written to the log THEN it SHALL contain plain text without ANSI escape codes.
5. IF the `logs/` directory does not exist THEN the script SHALL create it automatically.
6. WHEN the conversation starts THEN the log file path SHALL be printed to the terminal so the user knows where output is being saved.
7. WHEN the conversation ends THEN the log file SHALL be flushed and closed.

### Requirement 3

**User Story:** As a developer running the conversation script, I want agent messages color-coded by speaker in the terminal, so that I can distinguish speakers at a glance.

#### Acceptance Criteria

1. WHEN agent 1's message is printed THEN it SHALL use one ANSI terminal color (e.g., cyan).
2. WHEN agent 2's message is printed THEN it SHALL use a different ANSI terminal color (e.g., yellow).
3. WHEN the log file is written THEN it SHALL contain plain text without ANSI escape codes (this is covered by Requirement 2).

## Non-Functional Requirements

### Performance
- Log file writes shall not noticeably delay the conversation (buffered I/O is acceptable).

### Security
- Log files shall be written only to the local `logs/` directory; no network I/O introduced.

### Reliability
- If the log file cannot be created (e.g., permission error), the script SHALL print a warning and continue running without logging rather than crashing.

### Usability
- No new configuration flags or CLI arguments are required; the feature is always active.
