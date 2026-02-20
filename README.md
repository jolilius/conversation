# conversation

`conversation` simulates a back-and-forth dialogue between two AI agents using local [Ollama](https://ollama.com) models. Each agent has its own system prompt and model; the output of one becomes the input of the next. Conversations are logged to Markdown files in the `logs/` directory.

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

## Logs

Conversations are logged to the `logs/` directory as timestamped Markdown files (`conversation_YYYYMMDD_HHMMSS.md`). `--silent` suppresses terminal output but the log file is still written.
