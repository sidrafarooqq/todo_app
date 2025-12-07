import pytest
from datetime import datetime, timedelta
from src.models.task import Task

def test_task_creation():
    """
    Test that a Task object can be created successfully with valid inputs.
    """
    task = Task(id=1, title="Buy groceries", description="Milk, Eggs, Bread")
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, Eggs, Bread"
    assert task.status is False
    assert isinstance(task.created_at, datetime)
    assert isinstance(task.updated_at, datetime)
    assert task.created_at == task.updated_at # Should be same on creation

def test_task_creation_no_description():
    """
    Test that a Task object can be created without a description.
    """
    task = Task(id=2, title="Read a book")
    assert task.id == 2
    assert task.title == "Read a book"
    assert task.description is None
    assert task.status is False

def test_task_str_representation():
    """
    Test the string representation of the Task object.
    """
    task = Task(id=3, title="Walk the dog")
    expected_str_start = f"[ ] {task.id}: {task.title}"
    assert task.title in str(task)
    assert f"{task.id}" in str(task)
    assert expected_str_start in str(task)
    # Check for specific datetime format if required, but generally good enough

    task.status = True
    expected_str_complete = f"[✓] {task.id}: {task.title}"
    assert expected_str_complete in str(task)

def test_task_title_validation_empty():
    """
    Test that creating a Task with an empty title raises a ValueError.
    """
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        Task(id=4, title="")

def test_task_title_validation_whitespace():
    """
    Test that creating a Task with only whitespace as title raises a ValueError.
    """
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        Task(id=5, title="   ")

def test_task_toggle_status():
    """
    Test that the toggle_status method correctly changes the task status and updates timestamp.
    """
    task = Task(id=6, title="Initial task")
    original_updated_at = task.updated_at
    assert task.status is False

    # Toggle to True
    task.toggle_status()
    assert task.status is True
    assert task.updated_at > original_updated_at # Updated timestamp should be newer

    # Toggle back to False
    updated_at_after_first_toggle = task.updated_at
    task.toggle_status()
    assert task.status is False
    assert task.updated_at > updated_at_after_first_toggle # Updated timestamp should be newer

def test_task_title_stripping():
    """
    Test that the task title is stripped of leading/trailing whitespace.
    """
    task = Task(id=7, title="  Trimmed Task  ")
    assert task.title == "Trimmed Task"
