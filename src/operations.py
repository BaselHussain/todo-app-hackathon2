"""Operation flows for the Todo application - using validation and feedback skills."""

import sys
from pathlib import Path

# Add .claude/skills to path dynamically (cross-platform)
skills_path = Path(__file__).parent.parent / '.claude' / 'skills'
sys.path.insert(0, str(skills_path))

from input_validation_skill.validator import validate_title, validate_description
from error_feedback_skill.feedback import (
    show_empty_title_error,
    show_title_too_long_error,
    show_description_too_long_error,
    show_task_not_found_error,
    show_task_created_success,
    show_task_updated_success,
    show_task_deleted_success,
    show_task_completed_success,
)

from src.storage import TaskManager
from src.ui import get_input, get_int_input, show_error, show_success, display_task_list


def add_task_flow(manager: TaskManager) -> None:
    """
    Handle the add task operation - using input_validation_skill and error_feedback_skill.

    Args:
        manager: The TaskManager instance
    """
    print("--- Add New Task ---")

    # Get and validate title with re-prompting using validation skill
    while True:
        title = get_input("Enter task title: ")

        # Handle cancellation
        if title == "":
            return

        # Use validation skill
        title_validation = validate_title(title)

        if not title_validation["valid"]:
            error_msg = title_validation["error"]
            if "empty" in error_msg.lower():
                show_empty_title_error()
            elif "too long" in error_msg.lower():
                # Extract length from trimmed title
                trimmed = title.strip()
                show_title_too_long_error(len(trimmed))
            else:
                show_error(error_msg)
            continue

        # Valid title
        title = title_validation["title"]
        break

    # Get and validate description using validation skill
    description = get_input("Enter task description (optional, press Enter to skip): ")

    desc_validation = validate_description(description)
    if not desc_validation["valid"]:
        show_description_too_long_error(len(description))
        return

    description = desc_validation["description"]

    # Create task
    task = manager.add_task(title, description)

    # Use feedback skill for success message
    show_task_created_success(task.id)


def view_tasks_flow(manager: TaskManager) -> None:
    """
    Handle the view tasks operation.

    Args:
        manager: The TaskManager instance
    """
    tasks = manager.get_all_tasks()
    display_task_list(tasks)


def mark_complete_flow(manager: TaskManager) -> None:
    """
    Handle the mark task complete operation - using error_feedback_skill.

    Args:
        manager: The TaskManager instance
    """
    print("--- Mark Task Complete ---")

    task_id = get_int_input("Enter task ID to mark complete: ")

    if task_id is None:
        return

    task = manager.get_task(task_id)

    if task is None:
        show_task_not_found_error(task_id)
        return

    task.mark_complete()
    show_task_completed_success(task_id)


def update_task_flow(manager: TaskManager) -> None:
    """
    Handle the update task operation - using validation and feedback skills.

    Args:
        manager: The TaskManager instance
    """
    print("--- Update Task ---")

    task_id = get_int_input("Enter task ID to update: ")

    if task_id is None:
        return

    task = manager.get_task(task_id)

    if task is None:
        show_task_not_found_error(task_id)
        return

    # Show current values
    print(f"Current title: {task.title}")
    new_title = get_input("Enter new title (press Enter to keep current): ")

    # Validate new title if provided using validation skill
    if new_title.strip():
        title_validation = validate_title(new_title)
        if not title_validation["valid"]:
            error_msg = title_validation["error"]
            if "empty" in error_msg.lower():
                show_empty_title_error()
            elif "too long" in error_msg.lower():
                show_title_too_long_error(len(new_title.strip()))
            else:
                show_error(error_msg)
            return
        new_title = title_validation["title"]
    else:
        new_title = None

    # Show current description
    current_desc = task.description if task.description else "(none)"
    print(f"Current description: {current_desc}")
    new_description = get_input("Enter new description (press Enter to keep current): ")

    # Validate description if provided using validation skill
    if new_description and new_description.strip():
        desc_validation = validate_description(new_description)
        if not desc_validation["valid"]:
            show_description_too_long_error(len(new_description))
            return
        new_description = desc_validation["description"]
    else:
        new_description = None

    # Update task
    try:
        task.update(new_title, new_description)
        show_task_updated_success(task_id)
    except ValueError as e:
        show_error(str(e))


def delete_task_flow(manager: TaskManager) -> None:
    """
    Handle the delete task operation - using error_feedback_skill.

    Args:
        manager: The TaskManager instance
    """
    print("--- Delete Task ---")

    task_id = get_int_input("Enter task ID to delete: ")

    if task_id is None:
        return

    success = manager.delete_task(task_id)

    if success:
        show_task_deleted_success(task_id)
    else:
        show_task_not_found_error(task_id)
