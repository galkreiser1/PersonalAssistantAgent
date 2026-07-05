from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from openai import OpenAI
from openai.types.responses import FunctionToolParam

from task_tools import TaskTools


MODEL = "gpt-5.4-mini"
MAX_TOOL_ROUNDS = 5
SYSTEM_INSTRUCTIONS = (
    "You are a helpful personal task assistant. "
    "Use tools when the user wants to manage tasks."
)


class TaskAgent:
    def __init__(
        self,
        task_tools: TaskTools,
        trace_callback: Callable[[str], None] | None = None,
    ) -> None:
        self.task_tools = task_tools
        self.client = OpenAI()
        self.previous_response_id: str | None = None
        self.trace_callback = trace_callback

    @staticmethod
    def get_tool_definitions() -> list[FunctionToolParam]:
        return [
            {
                "type": "function",
                "name": "create_task",
                "description": "Create a new task in the user's todo list.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {
                            "type": "string",
                            "description": "The task title to save.",
                        },
                    },
                    "required": ["title"],
                    "additionalProperties": False,
                },
                "strict": True,
            },
            {
                "type": "function",
                "name": "list_tasks",
                "description": "List all tasks in the user's todo list.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": [],
                    "additionalProperties": False,
                },
                "strict": True,
            },
            {
                "type": "function",
                "name": "complete_task",
                "description": "Mark an existing task as completed by task id.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "task_id": {
                            "type": "string",
                            "description": "The id of the task to mark as completed.",
                        },
                    },
                    "required": ["task_id"],
                    "additionalProperties": False,
                },
                "strict": True,
            },
        ]

    def _execute_tool(self, tool_name: str, arguments: dict[str, Any]) -> str:
        if tool_name == "create_task":
            title = arguments.get("title")
            if not title:
                return "Missing required argument: title"
            return self.task_tools.create_task(title)

        if tool_name == "list_tasks":
            return self.task_tools.list_tasks()

        if tool_name == "complete_task":
            task_id = arguments.get("task_id")
            if not task_id:
                return "Missing required argument: task_id"
            return self.task_tools.complete_task(task_id)

        return f"Unknown tool: {tool_name}"

    def answer(self, user_input: str) -> str:
        next_input: str | list[dict[str, str]] = user_input

        for round_number in range(1, MAX_TOOL_ROUNDS + 1):
            self._trace(f"Agent round {round_number}")
            response = self.client.responses.create(
                model=MODEL,
                instructions=SYSTEM_INSTRUCTIONS,
                input=next_input,
                previous_response_id=self.previous_response_id,
                tools=self.get_tool_definitions(),
            )

            self.previous_response_id = response.id
            function_call_outputs = self._build_function_call_outputs(response.output)

            if not function_call_outputs:
                return response.output_text

            next_input = function_call_outputs

        return "I reached the maximum number of tool steps before finishing."

    def _build_function_call_outputs(self, response_output: list[Any]) -> list[dict[str, str]]:
        function_call_outputs: list[dict[str, str]] = []

        for item in response_output:
            if item.type != "function_call":
                continue

            arguments = json.loads(item.arguments)
            self._trace(f"Calling tool: {item.name}({arguments})")
            tool_result = self._execute_tool(item.name, arguments)
            self._trace(f"Tool result: {tool_result}")
            function_call_outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": tool_result,
                }
            )

        return function_call_outputs

    def _trace(self, message: str) -> None:
        if self.trace_callback:
            self.trace_callback(message)
