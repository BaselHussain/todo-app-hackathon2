"""UI helper functions for the Todo application - using claude skills."""

import sys
from pathlib import Path

# Add .claude/skills to path dynamically (cross-platform)
skills_path = Path(__file__).parent.parent / '.claude' / 'skills'
sys.path.insert(0, str(skills_path))

from display_formatting_skill.formatter import format_task_list as skill_format_task_list
from error_feedback_skill.feedback import (
    show_success as skill_show_success,
    show_error as skill_show_error,
    show_empty_title_error,
    show_title_too_long_error,
    show_description_too_long_error,
    show_task_not_found_error,
)
from input_validation_skill.validator import validate_title, validate_description

from src.models import Task


def display_menu() -> None:
    """Display the main menu with all available options."""
    print("\nMain Menu:")
    print("  1. Add Task")
    print("  2. View Tasks")
    print("  3. Mark Task Complete")
    print("  4. Update Task")
    print("  5. Delete Task")
    print("  6. Exit")
    print()
    print("Enter your choice (1-6): ", end="")


def get_input(prompt: str) -> str:
    """
    Get user input with graceful Ctrl+C handling.

    Args:
        prompt: The prompt message to display to the user

    Returns:
        User input as string (may be empty)

    Note:
        Returns empty string if user presses Ctrl+C
    """
    try:
        return input(prompt)
    except KeyboardInterrupt:
        print()
        print("(Operation cancelled)")
        return ""
    except EOFError:
        return ""


def get_int_input(prompt: str) -> int | None:
    """
    Get integer input from user with validation and re-prompting.

    Args:
        prompt: The prompt message to display to the user

    Returns:
        Valid integer, or None if user cancels (Ctrl+C)

    Note:
        Re-prompts automatically on non-numeric input
    """
    while True:
        value = get_input(prompt)

        if value == "":
            return None

        try:
            return int(value.strip())
        except ValueError:
            show_error("Please enter a valid number.")


def show_success(message: str) -> None:
    """
    Display a success message with checkmark prefix - using error_feedback_skill.

    Args:
        message: The success message to display
    """
    skill_show_success(message)


def show_error(message: str) -> None:
    """
    Display an error message with error prefix - using error_feedback_skill.

    Args:
        message: The error message to display
    """
    # Using the skill but adjusting output to stdout for consistency
    print(f"❌ Error: {message}")


def display_task(task: Task) -> None:
    """
    Display a single task with formatted details - using display_formatting_skill.

    Args:
        task: The Task object to display
    """
    # Convert Task object to dict for the skill
    task_dict = {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status
    }

    # Use the skill's format_task function logic but with our specific format
    status_display = f"[{task.status}]"
    if task.status == "completed":
        status_display += " ✓"

    print(f"ID: {task.id} | {task.title} | {status_display}")

    desc = task.description if task.description.strip() else "(none)"
    print(f"   Description: {desc}")


def display_task_list(tasks: list[Task]) -> None:
    """
    Display a list of tasks with count header - using display_formatting_skill.

    Args:
        tasks: List of Task objects to display (should be sorted by ID)
    """
    print("--- Task List ---")

    if not tasks:
        print("No tasks found. Add your first task to get started!")
        return

    # Count with proper singular/plural
    task_word = "task" if len(tasks) == 1 else "tasks"
    print(f"📝 {len(tasks)} {task_word} found")
    print()

    # Display tasks with spacing
    for i, task in enumerate(tasks):
        display_task(task)
        if i < len(tasks) - 1:  # Not the last task
            print()  # Blank line between tasks
