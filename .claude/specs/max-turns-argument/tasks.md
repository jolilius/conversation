# Tasks: max-turns-argument

## Task Overview

Two-line change in `conversation.py`: add `--max-turns N` to the argparse parser, then replace `config["max_turns"]` with a ternary that prefers the CLI value when supplied.

## Steering Document Compliance

All changes confined to `conversation.py`. No new files or dependencies.

## Task Dependencies

Task 2 depends on Task 1 (the argument must be registered before `parse_args()` runs, though both edits are in the same file and applied sequentially).

---

## Tasks

- [ ] 1. Add `--max-turns N` argument to the argparse parser
  - _File:_ `conversation.py` — `__main__` block, after the `--config` argument (lines 162-167), before `args = parser.parse_args()` (line 168)
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 2.1, 2.2_
  - _Leverage: /home/jolilius/src/conversation/conversation.py — existing `parser.add_argument("--config", ...)` block at lines 162-167_
  - Insert after the closing `)` of the `--config` block and before `args = parser.parse_args()`:
    ```python
    parser.add_argument(
        "--max-turns",
        type=int,
        default=None,
        metavar="N",
        help="Number of conversation turns, overrides max_turns in config (default: from config).",
    )
    ```
  - **Verification:** `uv run python conversation.py --help` shows `--max-turns N` in the output.

- [ ] 2. Replace `config["max_turns"]` with CLI-or-config ternary (depends on Task 1)
  - _File:_ `conversation.py` — `__main__` block, line 189
  - _Requirements: 1.1, 1.2, 2.1, 2.2_
  - _Leverage: /home/jolilius/src/conversation/conversation.py — `turns=config["max_turns"]` at line 189_
  - Replace the existing value:
    ```python
    # OLD:
        turns=config["max_turns"],

    # NEW:
        turns=args.max_turns if args.max_turns is not None else config["max_turns"],
    ```
  - **Verification:** `uv run python conversation.py --max-turns foo 2>&1 | grep "invalid int value"` returns a match; `uv run python conversation.py --max-turns 0` starts and exits immediately (0 turns, no Ollama call attempted beyond config load).
