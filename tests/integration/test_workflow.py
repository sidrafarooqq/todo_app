import pytest
from src.models.task import Task
from src.services.task_service import TaskService # This will be imported once TaskService exists
from src.ui.console import ConsoleUI # This will be imported once ConsoleUI exists
from unittest.mock import patch, MagicMock

# Helper to simulate input and capture output for testing CLI interactions
class MockIO:
    def __init__(self, inputs=None):
        self._inputs = inputs if inputs is not None else []
        self._outputs = []

    def input(self, prompt=""):
        if prompt: # Simulate printing prompt
            self._outputs.append(prompt.strip())
        if self._inputs:
            return self._inputs.pop(0)
        return "" # No more input

    def print(self, *args, **kwargs):
        self._outputs.append(" ".join(map(str, args)))

    def get_outputs(self):
        return self._outputs

def test_add_toggle_view_workflow():
    """
    Integration test for the full workflow: adding a task, toggling its status, and viewing.
    """
    service = TaskService() # Actual service instance
    mock_io = MockIO(inputs=[
        "add", "Buy milk", "Remember to get organic", # Add task
        "toggle", "1", # Toggle task 1
        "view", # View tasks
        "exit" # Exit application (if applicable, or just end test here)
    ])
    
    # Mock print and input built-ins
    with patch('builtins.input', side_effect=mock_io.input), \
         patch('builtins.print', side_effect=mock_io.print):
        
        # --- Simulate application flow (simplified for test) ---
        # In a real app, this would be main.py loop
        
        # Simulate 'add' command interaction
        # This part assumes ConsoleUI methods would call service methods
        # For a truly integrated test, you'd run the main app loop
        
        # Add task: "Buy milk"
        task = service.add_task(mock_io.input("Title: "), mock_io.input("Description: "))
        mock_io.print(f"Task added: {task.title}")

        # Toggle task: ID 1
        toggled_task = service.toggle_status(int(mock_io.input("Enter task ID to toggle: ")))
        if toggled_task:
            mock_io.print(f"Task {toggled_task.id} status toggled to {toggled_task.status}")
        else:
            mock_io.print("Task not found.")

        # View tasks
        tasks_to_display = service.get_all_tasks()
        for t in tasks_to_display:
            mock_io.print(str(t))

        # --- Assertions ---
        outputs = mock_io.get_outputs()
        
        # Check output for adding task
        assert "Title:" in outputs
        assert "Description:" in outputs
        assert "Task added: Buy milk" in outputs

        # Check output for toggling task
        assert "Enter task ID to toggle:" in outputs
        assert "Task 1 status toggled to True" in outputs # Initially false, so toggled to true

        # Check output for viewing tasks
        assert any("[✓] 1: Buy milk" in out for out in outputs) # Should be complete

        # Verify internal state of the service
        assert len(service.get_all_tasks()) == 1
        final_task = service.get_task_by_id(1)
        assert final_task is not None
        assert final_task.status is True # Should be complete
