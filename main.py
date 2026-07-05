import argparse

from task_agent import TaskAgent
from task_cli import TaskCli
from task_tools import TaskTools


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the personal task agent.")
    parser.add_argument(
        "--agent",
        choices=["manual", "sdk"],
        default="manual",
        help="Choose which agent implementation to use.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    task_tools = TaskTools()

    if args.agent == "sdk":
        from task_agent_sdk import TaskAgentSdk

        task_agent = TaskAgentSdk(task_tools)
    else:
        task_agent = TaskAgent(task_tools, trace_callback=TaskCli.print_trace)

    task_cli = TaskCli(task_agent=task_agent)
    task_cli.run()


if __name__ == '__main__':
    main()
