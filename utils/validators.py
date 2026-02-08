"""
Input Validators

Provides validation functions for user inputs in the todo application.
"""


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is non-empty and not just whitespace.

    Args:
        title (str): The title to validate

    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not isinstance(title, str):
        return False

    return bool(title.strip())


def validate_task_title_for_creation(title: str) -> tuple[bool, str]:
    """
    Validate that a task title is valid for task creation (non-empty).

    Args:
        title (str): The title to validate

    Returns:
        tuple[bool, str]: Tuple of (is_valid, error_message)
    """
    if not isinstance(title, str):
        return False, "Task title must be a string"

    if not title.strip():
        return False, "Task title cannot be empty"

    return True, ""


def validate_non_empty_title(title: str) -> bool:
    """
    Validate that a task title is not empty.

    Args:
        title (str): The title to validate

    Returns:
        bool: True if the title is not empty, False otherwise
    """
    if not isinstance(title, str):
        return False

    return bool(title.strip())


def validate_task_description(description: str) -> bool:
    """
    Validate that a task description is a string (can be empty).

    Args:
        description (str): The description to validate

    Returns:
        bool: True if the description is valid, False otherwise
    """
    return isinstance(description, str)


def validate_task_id(task_id: str) -> bool:
    """
    Validate that a task ID string can be converted to a positive integer.

    Args:
        task_id (str): The task ID string to validate

    Returns:
        bool: True if the task ID is valid, False otherwise
    """
    try:
        id_value = int(task_id)
        return id_value > 0
    except (ValueError, TypeError):
        return False


def sanitize_input(input_str: str) -> str:
    """
    Sanitize user input by stripping leading/trailing whitespace.

    Args:
        input_str (str): The input string to sanitize

    Returns:
        str: The sanitized string
    """
    if not isinstance(input_str, str):
        return ""
    return input_str.strip()


def is_positive_integer(value: str) -> bool:
    """
    Check if a string represents a positive integer.

    Args:
        value (str): The string to check

    Returns:
        bool: True if the string represents a positive integer, False otherwise
    """
    try:
        num = int(value)
        return num > 0
    except (ValueError, TypeError):
        return False