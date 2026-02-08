"""
Task Service

Handles all business logic for task operations including creating, retrieving,
updating, and deleting tasks. Uses in-memory storage for task persistence.
"""

from typing import Dict, List, Optional
from todo_app.models.task import Task


class TaskService:
    """
    A service class that handles all task-related business logic.

    This service manages tasks in memory using a dictionary for O(1) lookups
    and maintains a counter for generating unique task IDs.
    """

    def __init__(self):
        """
        Initialize the TaskService with empty storage and ID counter.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with auto-generated unique ID and default incomplete status.

        Args:
            title (str): Required title of the task
            description (Optional[str]): Optional description of the task

        Returns:
            Task: The newly created Task object

        Raises:
            ValueError: If title is empty or invalid
        """
        # Validate title before creating task
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string")

        # Create task with auto-generated ID
        new_task = Task(
            task_id=self._next_id,
            title=title.strip(),
            description=description,
            completed=False  # Default to incomplete
        )

        # Store the task
        self._tasks[self._next_id] = new_task

        # Increment the ID counter for the next task
        self._next_id += 1

        return new_task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List[Task]: A list of all tasks, sorted by ID
        """
        # Return tasks sorted by ID for consistent ordering
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description.

        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title for the task (if provided)
            description (Optional[str]): New description for the task (if provided)

        Returns:
            Optional[Task]: The updated task if successful, None if task doesn't exist

        Note:
            The task ID remains immutable during updates.
        """
        # Validate task_id
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]

        # Update title if provided
        if title is not None:
            # Validate that title is not empty if provided
            if not isinstance(title, str):
                raise ValueError("Task title must be a string")
            if not title.strip():
                raise ValueError("Task title must be a non-empty string")
            task.title = title.strip()

        # Update description if provided
        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Task description must be a string")
            task.description = description.strip() if description.strip() else None

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def toggle_task_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Optional[Task]: The updated task if successful, None if task doesn't exist
        """
        if task_id not in self._tasks:
            return None

        task = self._tasks[task_id]
        task.completed = not task.completed
        return task

    def get_next_available_id(self) -> int:
        """
        Get the next available task ID without creating a task.

        Returns:
            int: The next available task ID
        """
        return self._next_id