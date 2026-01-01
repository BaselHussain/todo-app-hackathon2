"""Task data model for the Todo application."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a todo item.

    Attributes:
        id: Unique integer identifier (immutable)
        title: Task title (1-500 chars, required)
        description: Task description (0-2000 chars, optional)
        status: Completion state ("pending" or "completed")
    """

    id: int
    title: str
    description: str = ""
    status: str = "pending"

    def mark_complete(self) -> None:
        """
        Mark this task as completed.

        Idempotent - calling multiple times has no additional effect.
        """
        self.status = "completed"

    def update(self, title: str | None = None, description: str | None = None) -> None:
        """
        Update task title and/or description.

        Args:
            title: New title (None = no change)
            description: New description (None = no change)

        Raises:
            ValueError: If title is empty or exceeds 500 chars
            ValueError: If description exceeds 2000 chars
        """
        if title is not None:
            # Validate title
            if not title.strip():
                raise ValueError("Title cannot be empty")
            if len(title) > 500:
                raise ValueError(
                    f"Title too long ({len(title)} chars). Maximum 500 characters allowed."
                )
            self.title = title

        if description is not None:
            # Validate description
            if len(description) > 2000:
                raise ValueError(
                    f"Description too long ({len(description)} chars). Maximum 2000 characters allowed."
                )
            self.description = description
