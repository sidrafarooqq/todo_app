from typing import Dict, Optional
from datetime import datetime # Added datetime import
from src.models.task import Task

class TaskService:
    """
    Manages CRUD operations for tasks in memory.
    """
    def __init__(self):
        """
        Initializes the TaskService with an empty dictionary for tasks
        and sets the next available ID.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Adds a new task to the in-memory storage.
        Generates an incrementing ID for the new task.
        """
        new_task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = new_task
        self._next_id += 1
        return new_task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.
        Returns the Task object if found, otherwise None.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieves all tasks currently in storage.
        Returns a list of Task objects.
        """
        return list(self._tasks.values())

    def toggle_status(self, task_id: int) -> Optional[Task]:
        """
        Toggles the completion status of a task.
        If the task exists, its status is flipped and the updated_at timestamp is refreshed.
        Returns the updated Task object if found, otherwise None.
        """
        task = self._tasks.get(task_id)
        if task:
            task.toggle_status()
        return task

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Updates an existing task's title and/or description.
        Returns the updated Task object if found, otherwise None.
        """
        task = self._tasks.get(task_id)
        if task:
            if title is not None:
                if not title.strip():
                    raise ValueError("Task title cannot be empty.")
                task.title = title.strip()
            if description is not None:
                task.description = description
            task.updated_at = datetime.now()
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.
        Returns True if the task was deleted, False otherwise.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
