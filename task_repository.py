from dataclasses import asdict
from pathlib import Path
import json
from task import Task

PROJECT_ROOT = Path(__file__).resolve().parent
TASKS_FILE = PROJECT_ROOT / "data" / "tasks.json"


class TaskRepository:
    def load_tasks(self) -> list[Task]:
        if not TASKS_FILE.exists():
            return []

        with open(TASKS_FILE) as f:
            tasks = json.load(f)
        return [Task(**task) for task in tasks]

    def save_tasks(self, tasks: list[Task]) -> None:
        TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(TASKS_FILE, 'w') as f:
            json.dump([asdict(task) for task in tasks], f)

    def get_next_id(self) -> int:
        tasks = self.load_tasks()
        if not tasks:
            return 1
        return max(task.id for task in tasks) + 1
