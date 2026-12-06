from src.services.task_manager import TaskManager


def test_empty_task_manager():
    manager = TaskManager()

    assert manager.list_tasks() == []


def test_add_task():
    manager = TaskManager()
    task = manager.add_task("Test task", "Test description")

    assert task.title == "Test task"
    assert len(manager.list_tasks()) == 1


def test_get_task():
    manager = TaskManager()
    task = manager.add_task("Test task", "Test description")

    assert manager.get_task(1) == task


def test_get_nonexistent_task():
    manager = TaskManager()

    assert manager.get_task(999) is None
