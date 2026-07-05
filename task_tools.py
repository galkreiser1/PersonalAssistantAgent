from task import Task
from task import Task
from task_repository import TaskRepository


class TaskTools:
    def __init__(self) -> None:
        self.task_repository = TaskRepository()

    def create_task(self, title: str) -> str:
        task_id = self.task_repository.get_next_id()
        new_task = Task(id=task_id, title=title)
        tasks = self.task_repository.load_tasks()
        tasks.append(new_task)
        self.task_repository.save_tasks(tasks)
        return f"Created task #{task_id}: {title}"

    def list_tasks(self) -> str:
        tasks: list[Task] = self.task_repository.load_tasks()
        if not tasks:
            return "No tasks yet."

        task_lines: list[str] = []
        for task in tasks:
            status = "done" if task.is_done else "todo"
            task_lines.append(f"{task.id}. [{status}] {task.title}")

        return "\n".join(task_lines)

    def complete_task(self, task_id: str) -> str:
        try:
            task_id_number = int(task_id)
        except ValueError:
            return "Task id must be a number."

        tasks = self.task_repository.load_tasks()
        found_task = next((task for task in tasks if task.id == task_id_number), None)

        if found_task is None:
            return f"Task #{task_id_number} was not found."

        found_task.is_done = True
        self.task_repository.save_tasks(tasks)
        return f"Completed task #{found_task.id}: {found_task.title}"

