# Tasks: readme

## Task Overview

Create `README.md` in the project root. Single new file; no changes to any existing source files.

## Steering Document Compliance

No `tech.md` or `structure.md` exist. Only `README.md` is created. No modifications to `conversation.py`, `pyproject.toml`, or any other existing file.

## Atomic Task Requirements

**Each task must meet these criteria for optimal agent execution:**
- **File Scope**: Touches 1-3 related files maximum
- **Time Boxing**: Completable in 15-30 minutes
- **Single Purpose**: One testable outcome per task
- **Specific Files**: Must specify exact files to create/modify
- **Agent-Friendly**: Clear input/output with minimal context switching

## Task Format Guidelines

- Use checkbox format: `- [ ] Task number. Task description`
- **Specify files**: Always include exact file paths to create/modify
- **Include implementation details** as bullet points
- Reference requirements using: `_Requirements: X.Y, Z.A_`
- Reference existing code to leverage using: `_Leverage: path/to/file_`
- Focus only on coding tasks (no deployment, user testing, etc.)
- **Avoid broad terms**: No "system", "integration", "complete" in task titles

## Task Dependencies

All tasks are sequential: each section builds on the previous so the file grows from top to bottom in one pass.

---

## Tasks

- [ ] 1. Create README.md with project overview section
  - _File:_ `README.md` (new file, project root)
  - _Requirements: 1.1, 1.2_
  - Write the file from scratch with the `# conversation` heading and a 2–3 sentence description that names Ollama and the two-agent simulation.
  - Content:
    ```markdown
    # conversation

    `conversation` simulates a back-and-forth dialogue between two AI agents using local [Ollama](https://ollama.com) models. Each agent has its own system prompt and model; the output of one becomes the input of the next. Conversations are logged to Markdown files in the `logs/` directory.
    ```
  - **Verification:** File exists at `README.md`; first line is `# conversation`; text mentions Ollama and two AI agents.

- [ ] 2. Add Prerequisites & Installation section
  - _File:_ `README.md`
  - _Requirements: 2.1, 2.2, 2.3, 2.4_
  - _Leverage: conversation.py (lines 160–175 for argparse), CLAUDE.md (uv sync command)_
  - Append after the overview paragraph.
  - Content:
    ```markdown
    ## Prerequisites & Installation

    **Prerequisites:**

    - [Ollama](https://ollama.com) installed and running
    - At least one model pulled (e.g. `ollama pull llama3.2`)
    - Python ≥ 3.14
    - [`uv`](https://docs.astral.sh/uv/)

    > **Note:** Ollama must be running and the configured model must be pulled before invoking the script. If Ollama is unreachable or the model is missing, the script will exit with an error from the `ollama` Python library.

    **Install dependencies:**

    ```bash
    uv sync
    ```
    ```
  - **Verification:** Section heading present; link to `https://ollama.com` present; `uv sync` in a code block; note about Ollama and model being required present.

- [ ] 3. Add Configuration section
  - _File:_ `README.md`
  - _Requirements: 3.1, 3.2, 3.3, 3.4_
  - _Leverage: conversation.py (lines 96–121 for load_config key derivation; lines 179–188 for config key names), config.md_
  - Append after the installation section.
  - Content:
    ```markdown
    ## Configuration

    `config.md` uses two distinct mechanisms: YAML frontmatter (between `---` delimiters) for simple scalar values, and `##`-headed Markdown sections whose headings are converted to config keys (lowercased, spaces replaced with underscores).

    **Frontmatter keys:**

    | Key | Description |
    |---|---|
    | `agent1_name` | Display name for agent 1 |
    | `agent1_model` | Ollama model tag for agent 1 (e.g. `llama3.2`) |
    | `agent2_name` | Display name for agent 2 |
    | `agent2_model` | Ollama model tag for agent 2 |
    | `opening_message` | First message sent to agent 1 to start the conversation |
    | `max_turns` | Number of back-and-forth turns to run |

    **System prompts** are supplied via `## Agent 1 System Prompt` and `## Agent 2 System Prompt` section headings. These headings are converted to config keys (`agent_1_system_prompt`, `agent_2_system_prompt`) — they are not YAML frontmatter fields.

    Multiple config files can coexist; select one at runtime with `--config PATH`.
    ```
  - **Verification:** Both mechanisms described; all 6 frontmatter keys in table; section heading mechanism explained; `--config` mentioned.

- [ ] 4. Add Usage & CLI Reference section
  - _File:_ `README.md`
  - _Requirements: 4.1, 4.2, 4.3_
  - _Leverage: conversation.py (lines 160–175 for argparse argument names, metavars, defaults)_
  - Append after the configuration section.
  - Content:
    ```markdown
    ## Usage

    ```bash
    uv run python conversation.py
    ```

    **CLI arguments:**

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
    ```
  - **Verification:** Basic run command present; all three CLI arguments in table with correct descriptions and defaults; at least two examples present.

- [ ] 5. Add Logs section
  - _File:_ `README.md`
  - _Requirements: 5.1, 5.2_
  - _Leverage: conversation.py (lines 18–43 for Logger log_dir default and filename pattern)_
  - Append after the usage section.
  - Content:
    ```markdown
    ## Logs

    Conversations are logged to the `logs/` directory as timestamped Markdown files (`conversation_YYYYMMDD_HHMMSS.md`). `--silent` suppresses terminal output but the log file is still written.
    ```
  - **Verification:** `logs/` directory mentioned; timestamped filename pattern mentioned; `--silent` / log interaction noted.
