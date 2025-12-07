from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    """
    Represents a single task in the ToDo application.
    """
    id: int
    title: str
    description: Optional[str] = None
    status: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        """
        Post-initialization hook for data validation.
        """
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty.")
        self.title = self.title.strip()

    def __str__(self) -> str:
        """
        Returns a string representation of the task for display.
        """
        status_char = "✓" if self.status else " "
        return f"[{status_char}] {self.id}: {self.title} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    def toggle_status(self):
        """
        Toggles the completion status of the task.
        """
        self.status = not self.status
        self.updated_at = datetime.now()
