import argparse
import sys
import yaml
import ollama
from datetime import datetime
from pathlib import Path

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule

_console = Console()
_console_err = Console(stderr=True)


class Logger:
    def __init__(self, agent1: "Agent", agent2: "Agent", silent: bool = False, log_dir: str = "logs"):
        timestamp = datetime.now()
        filename = f"conversation_{timestamp.strftime('%Y%m%d_%H%M%S')}.md"
        self._agent1_label = f"{agent1.name} ({agent1.model})"
        self._agent2_label = f"{agent2.name} ({agent2.model})"
        self._path = Path(log_dir) / filename
        self._silent = silent
        self._agent1 = agent1

        try:
            Path(log_dir).mkdir(parents=True, exist_ok=True)
            self._file = open(self._path, "w", encoding="utf-8")
            frontmatter = yaml.dump({
                "date": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                "agent1": self._agent1_label,
                "agent2": self._agent2_label,
            }, default_flow_style=False)
            self._file.write(f"---\n{frontmatter}---\n\n")
            if not self._silent:
                _console.print(f"Logging to: [dim]{self._path}[/dim]")
        except OSError as err:
            self._file = None
            if not self._silent:
                _console_err.print(
                    f"[yellow]Warning:[/yellow] could not create log file ({self._path}): {err}. Logging disabled."
                )

    def log_header(self):
        if not self._silent:
            _console.print(Rule(f"Conversation: {self._agent1_label} ↔ {self._agent2_label}"))
        if self._file:
            try:
                self._file.write(f"# Conversation: {self._agent1_label} <-> {self._agent2_label}\n\n")
                self._file.flush()
            except OSError as err:
                self._file = None
                if not self._silent:
                    _console_err.print(f"[yellow]Warning:[/yellow] log write failed: {err}. Logging disabled.")

    def log_turn(self, turn: int, turns: int):
        if not self._silent:
            _console.print(Rule(f"Turn {turn}/{turns}", style="dim"))
        if self._file:
            try:
                self._file.write(f"\n## Turn {turn}\n")
                self._file.flush()
            except OSError as err:
                self._file = None
                if not self._silent:
                    _console_err.print(f"[yellow]Warning:[/yellow] log write failed: {err}. Logging disabled.")

    def log_message(self, agent: "Agent", message: str):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not self._silent:
            color = "cyan" if agent is self._agent1 else "yellow"
            _console.print(Panel(
                Markdown(message),
                title=f"[bold]{agent.name}[/bold]",
                subtitle=f"[dim]{ts}[/dim]",
                border_style=color,
            ))
        if self._file:
            try:
                self._file.write(f"### {agent.name} \u2014 {ts}\n\n{message}\n\n")
                self._file.flush()
            except OSError as err:
                self._file = None
                if not self._silent:
                    _console_err.print(f"[yellow]Warning:[/yellow] log write failed: {err}. Logging disabled.")

    def close(self):
        if not self._silent:
            _console.print(Rule("Conversation ended"))
        if self._file:
            self._file.flush()
            self._file.close()


def load_config(path: str = "config.md") -> dict:
    with open(path) as f:
        content = f.read()

    if not content.startswith("---"):
        raise ValueError(f"{path}: must begin with a YAML frontmatter block (---)")

    _, frontmatter_text, body = content.split("---", 2)
    config = yaml.safe_load(frontmatter_text)

    # Parse ## sections from the markdown body into config keys.
    # Section heading "Agent 1 System Prompt" -> key "agent1_system_prompt"
    current_heading = None
    current_lines = []
    for line in body.splitlines():
        if line.startswith("## "):
            if current_heading is not None:
                config[current_heading] = "\n".join(current_lines).strip()
            current_heading = line[3:].strip().lower().replace(" ", "_")
            current_lines = []
        else:
            current_lines.append(line)
    if current_heading is not None:
        config[current_heading] = "\n".join(current_lines).strip()

    return config


class Agent:
    def __init__(self, name: str, model: str, system_prompt: str):
        self.name = name
        self.model = model
        self.messages = []
        if system_prompt:
            self.messages.append({"role": "system", "content": system_prompt})

    def respond(self, user_message: str) -> str:
        self.messages.append({"role": "user", "content": user_message})
        response = ollama.chat(model=self.model, messages=self.messages)
        reply = response["message"]["content"]
        self.messages.append({"role": "assistant", "content": reply})
        return reply


def run_conversation(agent1: Agent, agent2: Agent, opening_message: str, turns: int, logger: Logger):
    logger.log_header()

    current_message = opening_message

    for turn in range(1, turns + 1):
        logger.log_turn(turn, turns)

        reply1 = agent1.respond(current_message)
        logger.log_message(agent1, reply1)

        reply2 = agent2.respond(reply1)
        logger.log_message(agent2, reply2)

        current_message = reply2

    logger.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a conversation between two AI agents.")
    parser.add_argument("--silent", action="store_true", help="Suppress all terminal output.")
    parser.add_argument(
        "--config",
        default="config.md",
        metavar="PATH",
        help="Path to the config file (default: config.md).",
    )
    parser.add_argument(
        "--max-turns",
        type=int,
        default=None,
        metavar="N",
        help="Number of conversation turns, overrides max_turns in config (default: from config).",
    )
    args = parser.parse_args()

    config = load_config(args.config)

    agent1 = Agent(
        name=config["agent1_name"],
        model=config["agent1_model"],
        system_prompt=config["agent_1_system_prompt"],
    )
    agent2 = Agent(
        name=config["agent2_name"],
        model=config["agent2_model"],
        system_prompt=config["agent_2_system_prompt"],
    )

    logger = Logger(agent1, agent2, silent=args.silent)

    run_conversation(
        agent1=agent1,
        agent2=agent2,
        opening_message=config["opening_message"],
        turns=args.max_turns if args.max_turns is not None else config["max_turns"],
        logger=logger,
    )
