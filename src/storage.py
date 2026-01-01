"""Task storage manager for the Todo application."""

from src.models import Task


class TaskManager:
    """
    Manages in-memory task storage and ID generation.

    All operations are atomic (no partial updates).
    """

    def __init__(self) -> None:
        """Initialize empty task list and ID counter."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create and store a new task.

        Args:
            title: Task title (will be validated by Task class)
            description: Optional task description

        Returns:
            The newly created Task object

        Raises:
            ValueError: If validation fails
        """
        task = Task(
            id=self._next_id, title=title, description=description, status="pending"
        )
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get_task(self, task_id: int) -> Task | None:
        """
        Retrieve task by ID.

        Args:
            task_id: The task ID to find

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks sorted by ID ascending.

        Returns:
            List of tasks in creation order (sorted by ID)
        """
        return sorted(self._tasks, key=lambda t: t.id)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if task was deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False
