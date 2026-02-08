"""
Task Model

Represents a single task in the todo application with id, title, description, and completion status.
"""

from typing import Optional


class Task:
    """
    A class representing a task in the todo application.

    Attributes:
        id (int): Unique identifier for the task; immutable after creation
        title (str): Required title of the task; cannot be empty
        description (Optional[str]): Optional description of the task; can be empty/None
        completed (bool): Boolean indicating completion status; defaults to False
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Required title of the task
            description (Optional[str]): Optional description of the task
            completed (bool): Completion status of the task (defaults to False)

        Raises:
            ValueError: If task_id is not a positive integer or title is empty
        """
        # Validate task_id
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        # Validate title
        if not isinstance(title, str):
            raise ValueError("Task title must be a string")

        if not title.strip():
            raise ValueError("Task title must be a non-empty string")

        # Validate description if provided
        if description is not None and not isinstance(description, str):
            raise ValueError("Task description must be a string or None")

        # Validate completed status
        if not isinstance(completed, bool):
            raise ValueError("Task completion status must be a boolean")

        self._id = task_id
        self.title = title.strip()
        self.description = description.strip() if description and description.strip() else None
        self.completed = completed

    @property
    def id(self) -> int:
        """Get the task ID (immutable)."""
        return self._id

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    def __repr__(self) -> str:
        """
        String representation of the task.

        Returns:
            str: String representation of the task
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def __eq__(self, other) -> bool:
        """
        Compare two Task instances for equality.

        Args:
            other: Another object to compare with

        Returns:
            bool: True if both objects are equal, False otherwise
        """
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.completed == other.completed)