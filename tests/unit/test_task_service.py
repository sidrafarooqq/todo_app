import pytest
from src.services.task_service import TaskService # This will likely fail as TaskService doesn't exist yet
from src.models.task import Task # Assuming Task model is already defined

def test_task_service_initialization():
    """
    Test that TaskService can be initialized.
    """
    service = TaskService()
    assert service is not None
    assert service._tasks == {}
    assert service._next_id == 1

def test_add_task():
    """
    Test adding a task to the service.
    """
    service = TaskService()
    task = service.add_task("Test Task", "Description for test task")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Description for test task"
    assert task.status is False
    assert service._tasks[1] == task
    assert service._next_id == 2

    task2 = service.add_task("Another Task")
    assert task2.id == 2
    assert service._tasks[2] == task2
    assert service._next_id == 3

def test_add_task_empty_title_raises_error():
    """
    Test that adding a task with an empty title raises ValueError.
    """
    service = TaskService()
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        service.add_task("", "Invalid description")

def test_get_task_by_id():
    """
    Test retrieving a task by its ID.
    """
    service = TaskService()
    task1 = service.add_task("Task One")
    task2 = service.add_task("Task Two")

    retrieved_task = service.get_task_by_id(task1.id)
    assert retrieved_task == task1

    retrieved_task_none = service.get_task_by_id(999) # Non-existent ID
    assert retrieved_task_none is None

def test_toggle_status():
    """
    Test toggling the status of a task.
    """
    service = TaskService()
    task = service.add_task("Toggle Me")
    assert task.status is False

    # Toggle to complete
    toggled_task = service.toggle_status(task.id)
    assert toggled_task is not None
    assert toggled_task.status is True
    assert service._tasks[task.id].status is True

    # Toggle back to incomplete
    toggled_task_back = service.toggle_status(task.id)
    assert toggled_task_back is not None
    assert toggled_task_back.status is False
    assert service._tasks[task.id].status is False

def test_toggle_status_non_existent_task():
    """
    Test that toggling status for a non-existent task returns None.
    """
    service = TaskService()
    result = service.toggle_status(999)
    assert result is None

def test_get_all_tasks_empty():
    """
    Test retrieving all tasks when no tasks are present.
    """
    service = TaskService()
    assert service.get_all_tasks() == []

def test_get_all_tasks_with_tasks():
    """
    Test retrieving all tasks when tasks are present.
    """
    service = TaskService()
    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 2
    assert task1 in all_tasks
    assert task2 in all_tasks
