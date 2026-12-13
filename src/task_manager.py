
from dataclasses import dataclass, asdict
import json
from pathlib import Path


class TaskStorageError(Exception):
    """Raised when task data cannot be stored or loaded."""


@dataclass
class Task:
    id: int
    title: str
    completed: bool = False


def save_tasks(tasks: list[Task], file_path: str) -> None:
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data = [asdict(task) for task in tasks]

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    except (OSError, TypeError, ValueError) as exc:
        raise TaskStorageError("Unable to save tasks.") from exc


def load_tasks(file_path: str) -> list[Task]:
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return [Task(**item) for item in data]

    except (OSError, json.JSONDecodeError, TypeError, KeyError) as exc:
        raise TaskStorageError("Unable to load tasks.") from exc
