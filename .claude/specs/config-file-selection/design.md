# Design: config-file-selection

## Overview

Add `--config <path>` to the existing `argparse` parser in `__main__` and pass `args.config` to the already-parameterised `load_config(path)`. One line added, one line changed. No new classes, functions, or dependencies.

## Steering Document Alignment

No `tech.md` or `structure.md` exist. The single architectural rule is that all code lives in `conversation.py`. This design complies — only `conversation.py` is modified.

## Code Reuse Analysis

### Existing Components to Leverage

| Component | Location | Reuse |
|---|---|---|
| `argparse.ArgumentParser` | `__main__`, line 160 | Add one `add_argument` call to the existing parser |
| `load_config(path)` | line 96 | Already accepts a `path` parameter; just pass `args.config` |

### Integration Points

- `args.config` (new) feeds into `load_config(args.config)` replacing the current no-arg call at line 164.

## Architecture

```mermaid
flowchart TD
    A["__main__\n(argparse)"] -->|"--config path\n(default: 'config.md')"| B["load_config(path)"]
    A -->|"--silent"| C["Logger(silent=...)"]
    B --> D["config dict"]
    D --> E["Agent1 + Agent2"]
    E --> C
```

No structural change — `--config` is simply a new input to an existing function.

## Components and Interfaces

### `argparse` — updated

New argument added to the existing parser:

```python
parser.add_argument(
    "--config",
    default="config.md",
    metavar="PATH",
    help="Path to the config file (default: config.md).",
)
```

- `default="config.md"` preserves existing behaviour when the flag is omitted.
- `metavar="PATH"` makes `--help` output read `--config PATH` rather than `--config CONFIG`.
- No `type=` conversion — `load_config` opens the path itself, so path validation happens there naturally.

### `load_config` — unchanged

Signature is already `load_config(path: str = "config.md")`. No modification needed.

### `__main__` — one call site updated

```python
# OLD:
config = load_config()

# NEW:
config = load_config(args.config)
```

## Data Models

No new data models. `args.config` is a plain `str`.

## Error Handling

| Scenario | Behaviour |
|---|---|
| `--config` omitted | `args.config == "config.md"`, same as today |
| File not found | `FileNotFoundError` from `open()` in `load_config` propagates; Python prints traceback, exits non-zero |
| Invalid frontmatter | `ValueError` from `load_config` propagates; Python prints traceback, exits non-zero |
| `--config` passed without a value | `argparse` prints usage error to stderr and exits non-zero (standard behaviour) |

## Testing Strategy

1. **Default behaviour** — run `uv run python conversation.py --help` and confirm `--config PATH` appears with the default noted.
2. **Custom config** — create a minimal valid config file, run with `--config <path>`, confirm it loads without error (up to the Ollama call).
3. **Missing file** — run `uv run python conversation.py --config nonexistent.md` and confirm a `FileNotFoundError` traceback is printed.

## File Change Summary

| File | Change |
|---|---|
| `conversation.py` | Add `--config PATH` argument to parser; change `load_config()` → `load_config(args.config)` |
