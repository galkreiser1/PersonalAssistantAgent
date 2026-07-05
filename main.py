from task_agent import TaskAgent
from task_cli import TaskCli
from task_tools import TaskTools


def main() -> None:
    task_agent = TaskAgent(TaskTools(), trace_callback=TaskCli.print_trace)
    task_cli = TaskCli(task_agent)
    task_cli.run()


if __name__ == '__main__':
    main()
