from dataclasses import dataclass


@dataclass
class Task:
    id: int
    title: str
    is_done: bool = False

