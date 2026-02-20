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
