"""
Main Application Entry Point

Console-based todo application that implements core CRUD functionality
for managing tasks with unique IDs, titles, descriptions, and completion status.
"""

import sys
from todo_app.services.task_service import TaskService
from todo_app.cli.menu import display_menu, handle_user_choice


def main():
    """
    Main function to run the todo application.
    Initializes the task service and starts the menu loop.
    """
    print("Welcome to the Todo Application!")
    print()

    try:
        # Initialize the task service
        task_service = TaskService()

        # Main application loop
        while True:
            # Display the menu
            display_menu()

            # Get user choice
            try:
                choice = input("Choose an option: ").strip()

                # Handle the user's choice
                should_continue = handle_user_choice(choice, task_service)

                # If user chose to exit, break the loop
                if not should_continue:
                    print("\nGoodbye!")
                    break

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nAn unexpected error occurred: {e}")
                print("Please try again.\n")

    except Exception as e:
        print(f"Failed to initialize the application: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()