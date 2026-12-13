
import json
import pytest

from src.task_manager import (
    Task,
    TaskStorageError,
    save_tasks,
    load_tasks,
)


def test_save_and_load_tasks(tmp_path):
    file_path = tmp_path / "tasks.json"

    tasks = [
        Task(1, "Learn Python"),
        Task(2, "Practice REST API", True),
    ]

    save_tasks(tasks, str(file_path))
    loaded_tasks = load_tasks(str(file_path))

    assert loaded_tasks == tasks


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    assert load_tasks(str(file_path)) == []


def test_save_tasks_creates_json(tmp_path):
    file_path = tmp_path / "tasks.json"

    save_tasks([Task(1, "Test JSON")], str(file_path))

    data = json.loads(file_path.read_text(encoding="utf-8"))

    assert data[0]["title"] == "Test JSON"
    assert data[0]["completed"] is False


def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(TaskStorageError):
        load_tasks(str(file_path))
