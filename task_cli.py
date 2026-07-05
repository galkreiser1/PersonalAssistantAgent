from __future__ import annotations

from typing import Protocol


EXIT_COMMANDS = {"exit", "quit", "q"}
GRAY = "\033[90m"
RESET = "\033[0m"


class TaskAgentProtocol(Protocol):
    def answer(self, user_input: str) -> str:
        ...


class TaskCli:
    def __init__(self, task_agent: TaskAgentProtocol) -> None:
        self.task_agent = task_agent

    def run(self) -> None:
        self._print_help()

        while True:
            user_input = input("\n> ").strip()

            if not user_input:
                continue

            if user_input.lower() in EXIT_COMMANDS:
                print("Bye.")
                break

            response = self._handle_input(user_input)

            if response:
                print(response)

    def _handle_input(self, user_input: str) -> str:
        if user_input.lower() == "help":
            self._print_help()
            return ""

        return self.task_agent.answer(user_input)

    @staticmethod
    def _print_help() -> None:
        print("Personal Task Agent")
        print("Type naturally, for example:")
        print("  remind me to get a haircut")
        print("  show my tasks")
        print("  mark task 1 as done")
        print("Type 'exit' to quit.")

    @staticmethod
    def print_trace(message: str) -> None:
        print(f"{GRAY}{message}{RESET}")
