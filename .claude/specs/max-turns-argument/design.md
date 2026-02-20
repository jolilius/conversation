# Design: max-turns-argument

## Overview

Add `--max-turns N` to the existing `argparse` parser in `__main__` with `type=int, default=None`. Replace `turns=config["max_turns"]` with `turns=args.max_turns if args.max_turns is not None else config["max_turns"]`. Two lines changed, nothing else.

## Steering Document Alignment

No `tech.md` or `structure.md` exist. All code lives in `conversation.py`. This design complies — only `conversation.py` is modified.

## Code Reuse Analysis

### Existing Components to Leverage

| Component | Location | Reuse |
|---|---|---|
| `argparse.ArgumentParser` | `__main__`, line 160 | Add one `add_argument` call to the existing parser |
| `run_conversation(turns=...)` | line 140 | Already accepts `turns: int`; no change needed |
| `config["max_turns"]` | line 189 | Becomes the fallback when `--max-turns` is not supplied |

### Integration Points

- `args.max_turns` (new, `int | None`) feeds into a one-liner that selects between the CLI value and the config value before passing to `run_conversation`.

## Architecture

```mermaid
flowchart TD
    A["__main__\n(argparse)"] -->|"--max-turns N\n(default: None)"| B["turns resolution\nargs.max_turns ?? config['max_turns']"]
    A -->|"--config PATH"| C["load_config(path)"]
    C --> D["config dict"]
    D -->|"config['max_turns']"| B
    B -->|"turns: int"| E["run_conversation()"]
```

## Components and Interfaces

### `argparse` — updated

New argument added after the existing `--config` argument:

```python
parser.add_argument(
    "--max-turns",
    type=int,
    default=None,
    metavar="N",
    help="Number of conversation turns, overrides max_turns in config (default: from config).",
)
```

- `type=int` — `argparse` rejects non-integer input with a usage error before any further code runs.
- `default=None` — distinguishes "not supplied" from any integer value, including 0.
- `metavar="N"` — `--help` reads `--max-turns N`.

### `__main__` — turns resolution

```python
# OLD:
turns=config["max_turns"],

# NEW:
turns=args.max_turns if args.max_turns is not None else config["max_turns"],
```

`argparse` maps `--max-turns` to `args.max_turns` (hyphen → underscore automatically).

### `run_conversation` — unchanged

No modification needed. Already accepts `turns: int`.

## Data Models

No new data models. `args.max_turns` is `int | None`.

## Error Handling

| Scenario | Behaviour |
|---|---|
| `--max-turns` omitted | `args.max_turns is None`; falls through to `config["max_turns"]` |
| Valid integer supplied | Used directly |
| Non-integer (e.g. `foo`, `2.5`) | `argparse` prints usage error to stderr, exits non-zero — before config is loaded |
| Negative integer | Accepted; `range(1, turns+1)` produces zero iterations, conversation ends immediately |
| 0 supplied | Accepted; same zero-iteration behaviour |
| `config["max_turns"]` absent and flag omitted | Pre-existing `KeyError` — out of scope |

## Testing Strategy

1. **Default** — run `uv run python conversation.py --help` and confirm `--max-turns N` appears.
2. **Override** — run `uv run python conversation.py --max-turns 0` with a valid config; confirm the script starts and ends immediately (0 turns).
3. **Invalid** — run `uv run python conversation.py --max-turns foo 2>&1 | grep "invalid int value"` and confirm argparse error.

## File Change Summary

| File | Change |
|---|---|
| `conversation.py` | Add `--max-turns N` to parser; replace `config["max_turns"]` with ternary expression |
