import pytest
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

def test_toggle_non_existent_task_error_handling():
    """
    Integration test for error handling when toggling a non-existent task.
    """
    service = TaskService() # Actual service instance
    mock_io = MockIO(inputs=[
        "toggle", "999", # Try to toggle non-existent task
        "exit"
    ])
    
    with patch('builtins.input', side_effect=mock_io.input), \
         patch('builtins.print', side_effect=mock_io.print):
        
        # Simulate 'toggle' command interaction for a non-existent ID
        task_id_to_toggle = int(mock_io.input("Enter task ID to toggle: "))
        toggled_task = service.toggle_status(task_id_to_toggle)
        if toggled_task:
            mock_io.print(f"Task {toggled_task.id} status toggled to {toggled_task.status}")
        else:
            mock_io.print(f"Error: Task with ID {task_id_to_toggle} not found.")

        # --- Assertions ---
        outputs = mock_io.get_outputs()
        
        assert "Enter task ID to toggle:" in outputs
        assert "Error: Task with ID 999 not found." in outputs
        
        # Verify no tasks were added or modified
        assert len(service.get_all_tasks()) == 0
