# Tasks: config-file-selection

## Task Overview

Two-line change in `conversation.py`: add `--config PATH` to the argparse parser, then pass `args.config` to `load_config()`.

## Steering Document Compliance

All changes confined to `conversation.py`. No new files or dependencies.

## Task Dependencies

Task 2 depends on Task 1 (parser must have the argument before `parse_args()` is called, though both edits are in the same file and can be applied in sequence).

---

## Tasks

- [ ] 1. Add `--config PATH` argument to the argparse parser
  - _File:_ `conversation.py` — `__main__` block, after the `--silent` argument (line 161)
  - _Requirements: 1.1, 1.2, 1.5, 2.1, 2.2, 2.3_
  - _Leverage: /home/jolilius/src/conversation/conversation.py — existing `parser.add_argument("--silent", ...)` at line 161_
  - Insert the following line after `parser.add_argument("--silent", ...)`:
    ```python
    parser.add_argument(
        "--config",
        default="config.md",
        metavar="PATH",
        help="Path to the config file (default: config.md).",
    )
    ```
  - **Verification:** `uv run python conversation.py --help` shows `--config PATH` with the default noted in the help text.

- [ ] 2. Pass `args.config` to `load_config` (depends on Task 1)
  - _File:_ `conversation.py` — `__main__` block, line 164
  - _Requirements: 1.1, 1.2, 1.3, 1.4_
  - _Leverage: /home/jolilius/src/conversation/conversation.py — `load_config()` call at line 164; `load_config(path: str = "config.md")` signature at line 96_
  - Replace the no-argument call:
    ```python
    # OLD:
    config = load_config()

    # NEW:
    config = load_config(args.config)
    ```
  - **Verification:** `uv run python conversation.py --config nonexistent.md 2>&1 | grep FileNotFoundError` returns a match, confirming the path is passed through.
