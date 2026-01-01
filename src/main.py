"""Main entry point for the Todo application."""

from src.storage import TaskManager
from src.operations import (
    add_task_flow,
    view_tasks_flow,
    mark_complete_flow,
    update_task_flow,
    delete_task_flow,
)
from src.ui import display_menu, get_input, show_error


def main() -> None:
    """Main application entry point with menu loop."""
    manager = TaskManager()

    # Welcome message
    print("=" * 40)
    print("   📝 Todo App - In-Memory Console")
    print("=" * 40)
    print()

    # Main loop
    while True:
        display_menu()
        choice = get_input("")  # Prompt already shown by display_menu
        print()  # Blank line after input for spacing

        if choice == "1":
            add_task_flow(manager)
        elif choice == "2":
            view_tasks_flow(manager)
        elif choice == "3":
            mark_complete_flow(manager)
        elif choice == "4":
            update_task_flow(manager)
        elif choice == "5":
            delete_task_flow(manager)
        elif choice == "6":
            print("Thanks for using Todo App! Goodbye! 👋")
            break
        else:
            if choice:  # Only show error if user entered something
                show_error("Invalid choice. Please enter 1-6.")

        print()  # Blank line between operations


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print()
        show_error(f"An unexpected error occurred: {e}")
        print("Please restart the application.")
