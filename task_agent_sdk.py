from agents import Agent, Runner, SQLiteSession, function_tool

from task_tools import TaskTools


MODEL = "gpt-5.4-mini"
SYSTEM_INSTRUCTIONS = (
    "You are a helpful personal task assistant. "
    "Use tools when the user wants to manage tasks. "
)

class TaskAgentSdk:
    def __init__(self, task_tools: TaskTools) -> None:
        self.task_tools = task_tools
        self.agent = self._create_agent()
        self.session = SQLiteSession("personal_task_agent")

    def _create_agent(self) -> Agent:
        @function_tool
        def create_task(title: str) -> str:
            """Create a new task in the user's todo list."""
            return self.task_tools.create_task(title)

        @function_tool
        def list_tasks() -> str:
            """List all tasks in the user's todo list."""
            return self.task_tools.list_tasks()

        @function_tool
        def complete_task(task_id: str) -> str:
            """Mark an existing task as completed by task id."""
            return self.task_tools.complete_task(task_id)

        return Agent(
            name="Personal Task Agent",
            model=MODEL,
            instructions=SYSTEM_INSTRUCTIONS,
            tools=[create_task, list_tasks, complete_task],
        )

    def answer(self, user_input: str) -> str:
        result = Runner.run_sync(
            self.agent,
            user_input,
            session=self.session,
            max_turns=5,
        )

        return str(result.final_output)



