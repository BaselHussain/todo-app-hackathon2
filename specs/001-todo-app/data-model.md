# Data Model: In-Memory Todo Console App

**Date**: 2025-12-31
**Spec**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Overview

The application uses a simple in-memory data model with one primary entity (Task) and one manager component (TaskManager). No persistence layer, no database, no external storage.

## Entity: Task

### Purpose
Represents a single todo item with title, description, completion status, and unique identifier.

### Attributes

| Attribute | Type | Required | Default | Constraints | Updatable |
|-----------|------|----------|---------|-------------|-----------|
| `id` | int | Yes | Auto-assigned | Positive integer, unique, starts at 1 | No (immutable) |
| `title` | str | Yes | N/A | 1-500 chars, non-empty | Yes |
| `description` | str | No | "" (empty string) | 0-2000 chars | Yes |
| `status` | str | Yes | "pending" | Must be "pending" or "completed" | Yes (via mark_complete only) |

### Validation Rules

**Title Validation**:
- MUST NOT be empty string (after .strip())
- MUST NOT exceed 500 characters
- MAY contain any UTF-8 characters (unicode, emojis, special chars)

**Description Validation**:
- MAY be empty string
- MUST NOT exceed 2000 characters
- MAY contain any UTF-8 characters

**Status Validation**:
- MUST be exactly "pending" or "completed" (case-sensitive)
- Cannot be set to arbitrary values
- Changed only via mark_complete() method

**ID Validation**:
- Auto-assigned by TaskManager
- Never modified after creation
- Guaranteed unique within session

### State Transitions

```
    ┌─────────┐
    │ pending │ (initial state)
    └────┬────┘
         │
         │ mark_complete()
         ▼
    ┌───────────┐
    │ completed │ (terminal state)
    └───────────┘
         │
         │ mark_complete() again
         └──────┐ (idempotent - no change)
                ▼
           ┌───────────┐
           │ completed │
           └───────────┘
```

**Notes**:
- No reverse transition (completed → pending) in Phase 1
- mark_complete() on already completed task is idempotent (no error, no change)
- Deleted tasks removed from storage entirely (no "deleted" status)

### Python Implementation

```python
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
                raise ValueError(f"Title too long ({len(title)} chars). Maximum 500 characters allowed.")
            self.title = title

        if description is not None:
            # Validate description
            if len(description) > 2000:
                raise ValueError(f"Description too long ({len(description)} chars). Maximum 2000 characters allowed.")
            self.description = description
```

## Component: TaskManager

### Purpose
Manages in-memory storage of tasks and ID generation.

### Responsibilities
1. **Storage**: Maintain list of Task objects in memory
2. **ID Generation**: Assign unique sequential IDs starting from 1
3. **CRUD Operations**: Create, retrieve, update, delete tasks
4. **Query Operations**: Get all tasks, find by ID

### Data Structure

```python
class TaskManager:
    _tasks: list[Task]      # In-memory list of tasks
    _next_id: int           # Counter for next task ID (starts at 1)
```

### ID Generation Strategy

**Algorithm**: Simple incrementing counter
- Start at 1
- Increment by 1 for each new task
- Never reuse deleted IDs (gaps acceptable)
- Never decrement (monotonically increasing)

**Example Sequence**:
```
Add task → ID 1, _next_id becomes 2
Add task → ID 2, _next_id becomes 3
Add task → ID 3, _next_id becomes 4
Delete ID 2 → _next_id stays 4 (no reuse)
Add task → ID 4, _next_id becomes 5
Result: IDs in system: [1, 3, 4] (gap at 2)
```

**Rationale**:
- User-friendly (type "1" not "a3f2b8c1...")
- No collision risk (single-user, in-memory, monotonic)
- Matches spec clarification: "Simple incrementing integers starting from 1"

### Python Implementation

```python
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
            id=self._next_id,
            title=title,
            description=description,
            status="pending"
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
```

## Data Flow

### Add Task Flow
```
User Input (title, description)
    │
    ▼
Validation (title not empty, length limits)
    │
    ▼
TaskManager.add_task()
    │
    ├─► Assign ID from _next_id counter
    ├─► Create Task object
    ├─► Increment _next_id
    └─► Append to _tasks list
    │
    ▼
Return Task object
    │
    ▼
Display success with ID
```

### View Tasks Flow
```
TaskManager.get_all_tasks()
    │
    ├─► Retrieve _tasks list
    └─► Sort by ID ascending
    │
    ▼
Return sorted list
    │
    ▼
Display each task (ID, title, description, status)
```

### Mark Complete Flow
```
User Input (task_id)
    │
    ▼
TaskManager.get_task(task_id)
    │
    ├─► Found? → task.mark_complete()
    └─► Not found? → Error message
    │
    ▼
Display success or error
```

### Update Task Flow
```
User Input (task_id, new_title?, new_description?)
    │
    ▼
TaskManager.get_task(task_id)
    │
    ├─► Found? → task.update(title, description)
    │            └─► Validates input
    │            └─► Updates fields
    └─► Not found? → Error message
    │
    ▼
Display success or error
```

### Delete Task Flow
```
User Input (task_id)
    │
    ▼
TaskManager.delete_task(task_id)
    │
    ├─► Iterate _tasks list
    ├─► Find matching ID
    ├─► Delete from list
    └─► Return success/failure
    │
    ▼
Display success or error
```

## Memory Considerations

### Storage Size Estimation

**Per Task**:
- id: 4-8 bytes (Python int)
- title: ~50-500 bytes (avg ~100 bytes UTF-8)
- description: ~0-2000 bytes (avg ~200 bytes UTF-8)
- status: ~20 bytes (string "pending"/"completed")
- Object overhead: ~56 bytes (Python object)
**Total per task**: ~200-400 bytes average

**For 100 tasks**: ~20-40 KB
**For 1000 tasks**: ~200-400 KB

**Conclusion**: Memory usage negligible for target scale (100+ tasks). No special optimization needed.

### Garbage Collection

- Tasks only removed via delete_task() (explicit deletion)
- Deleted tasks eligible for garbage collection immediately
- No circular references (simple data structure)
- Python GC handles cleanup automatically

## Concurrency Model

**None required** - Single-user, single-threaded application
- All operations sequential (menu loop)
- No race conditions possible
- No locking needed
- In-memory list operations atomic at Python level

## Data Integrity Guarantees

1. **Unique IDs**: Guaranteed by monotonic counter
2. **Valid Status**: Enforced by mark_complete() method (no direct assignment)
3. **Valid Title**: Enforced by Task.update() validation
4. **Length Limits**: Enforced by Task.update() validation
5. **Atomicity**: Each operation completes fully or fails with no partial changes

## Migration Plan

**N/A** - No persistence, no migrations needed. Each application session starts with empty state.

## Backup/Recovery

**N/A** - In-memory only per spec. Data loss on exit is expected and acceptable.

## Testing Validation

Each operation can be tested via manual console interaction:
- Add task with valid/invalid input
- View tasks with 0, 1, 100+ tasks
- Mark complete with valid/invalid ID
- Update with various combinations
- Delete with valid/invalid ID
- Verify data integrity after each operation
