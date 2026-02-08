"""
Menu Interface

Provides the console interface for the todo application, including menu display
and user input handling for all task operations.
"""

from typing import Optional
from todo_app.services.task_service import TaskService
from todo_app.utils.validators import validate_non_empty_title


def display_menu():
    """
    Display the main menu options to the user.
    """
    print("="*40)
    print("           TODO APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("="*40)
    print()


def get_task_details_from_user() -> tuple[str, Optional[str]]:
    """
    Get task details (title and description) from user input.

    Returns:
        tuple[str, Optional[str]]: A tuple containing the title and optional description
    """
    title = input("Enter task title: ").strip()

    # Ensure title is not empty
    while not validate_non_empty_title(title):
        print("Task title cannot be empty. Please try again.")
        title = input("Enter task title: ").strip()

    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None

    return title, description


def add_task(task_service: TaskService):
    """
    Handle the add task functionality by getting user input and creating a new task.

    Args:
        task_service (TaskService): The task service to use for creating the task
    """
    try:
        title, description = get_task_details_from_user()

        # Create the task
        new_task = task_service.create_task(title=title, description=description)

        print(f"\nTask added successfully with ID {new_task.id}!\n")

    except ValueError as e:
        print(f"\nError: {e}\n")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}\n")


def view_tasks(task_service: TaskService):
    """
    Display all tasks in the task service.

    Args:
        task_service (TaskService): The task service to retrieve tasks from
    """
    tasks = task_service.get_all_tasks()

    if not tasks:
        print("\n" + "="*50)
        print("No tasks found.")
        print("="*50 + "\n")
        return

    print("\n" + "="*80)
    print(f"{'TASK LIST':^80}")
    print("="*80)
    print(f"{'ID':<5} {'TITLE':<30} {'DESCRIPTION':<25} {'STATUS':<15}")
    print("-"*80)

    for task in tasks:
        status = "✓ Complete" if task.completed else "○ Incomplete"
        description = task.description if task.description else "No description"
        print(f"{task.id:<5} {task.title[:30]:<30} {description[:25]:<25} {status:<15}")

    print("="*80 + "\n")


def get_task_id_from_user(prompt: str = "Enter task ID: ") -> Optional[int]:
    """
    Get a task ID from user input and validate it.

    Args:
        prompt (str): The prompt to display to the user

    Returns:
        Optional[int]: The task ID if valid, None if invalid
    """
    try:
        task_id_input = input(prompt).strip()

        # Check if input is a positive integer
        if not task_id_input.isdigit() or int(task_id_input) <= 0:
            print("Invalid task ID. Please enter a positive integer.\n")
            return None

        task_id = int(task_id_input)
        return task_id
    except ValueError:
        print("Invalid task ID. Please enter a valid integer.\n")
        return None


def update_task(task_service: TaskService):
    """
    Handle the update task functionality by getting user input and updating an existing task.

    Args:
        task_service (TaskService): The task service to use for updating the task
    """
    task_id = get_task_id_from_user("Enter the ID of the task to update: ")
    if task_id is None:
        return

    # Check if task exists
    existing_task = task_service.get_task_by_id(task_id)
    if not existing_task:
        print(f"No task found with ID {task_id}.\n")
        return

    print(f"Updating task ID {task_id}: '{existing_task.title}'")

    # Get new title (keep existing if empty input)
    new_title_input = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
    new_title = new_title_input if new_title_input else existing_task.title

    # Get new description (keep existing if empty input)
    current_desc = existing_task.description if existing_task.description else ""
    new_desc_input = input(f"Enter new description (current: '{current_desc}', press Enter to keep current): ").strip()
    new_description = new_desc_input if new_desc_input != "" else existing_task.description

    try:
        updated_task = task_service.update_task(task_id, title=new_title, description=new_description)

        if updated_task:
            print(f"Task {task_id} updated successfully!\n")
        else:
            print(f"Failed to update task {task_id}.\n")

    except ValueError as e:
        print(f"\nError: {e}\n")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}\n")


def delete_task(task_service: TaskService):
    """
    Handle the delete task functionality by getting user input and deleting an existing task.

    Args:
        task_service (TaskService): The task service to use for deleting the task
    """
    task_id = get_task_id_from_user("Enter the ID of the task to delete: ")
    if task_id is None:
        return

    # Confirm deletion
    existing_task = task_service.get_task_by_id(task_id)
    if not existing_task:
        print(f"No task found with ID {task_id}.\n")
        return

    print(f"You are about to delete task ID {task_id}: '{existing_task.title}'")
    confirm = input("Are you sure? (y/N): ").strip().lower()

    if confirm in ['y', 'yes']:
        deleted = task_service.delete_task(task_id)
        if deleted:
            print(f"Task {task_id} deleted successfully!\n")
        else:
            print(f"Failed to delete task {task_id}.\n")
    else:
        print("Deletion cancelled.\n")


def toggle_task_status(task_service: TaskService):
    """
    Handle the toggle task status functionality by getting user input and toggling an existing task's status.

    Args:
        task_service (TaskService): The task service to use for toggling the task status
    """
    task_id = get_task_id_from_user("Enter the ID of the task to toggle: ")
    if task_id is None:
        return

    # Check if task exists
    existing_task = task_service.get_task_by_id(task_id)
    if not existing_task:
        print(f"No task found with ID {task_id}.\n")
        return

    updated_task = task_service.toggle_task_status(task_id)

    if updated_task:
        status = "✓ Complete" if updated_task.completed else "○ Incomplete"
        print(f"Task {task_id} status updated to: {status}\n")
    else:
        print(f"Failed to toggle status for task {task_id}.\n")


def handle_user_choice(choice: str, task_service: TaskService) -> bool:
    """
    Handle the user's menu choice and execute the appropriate function.

    Args:
        choice (str): The user's menu choice
        task_service (TaskService): The task service to use for operations

    Returns:
        bool: True if the application should continue, False if it should exit
    """
    if choice == "1":
        add_task(task_service)
    elif choice == "2":
        view_tasks(task_service)
    elif choice == "3":
        update_task(task_service)
    elif choice == "4":
        delete_task(task_service)
    elif choice == "5":
        toggle_task_status(task_service)
    elif choice == "6":
        return False  # Signal to exit the application
    else:
        print("Invalid choice. Please enter a number between 1 and 6.\n")

    return True  # Continue the application