# Feature Specification: In-Memory Todo Console App

**Feature Branch**: `main` (Phase 1 - no feature branch)
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "In-Memory Todo Console App (Phase 1) - Command-line todo application that stores tasks in memory (no persistence). Core features"

## Clarifications

### Session 2025-12-31

- Q: When a user attempts to add or update a task with an empty title, how should the system respond? → A: Show error "Title cannot be empty" and re-prompt for title (keep description in memory)
- Q: Which ID format should be used for task identification? → A: Simple incrementing integers starting from 1
- Q: When viewing all tasks, in what order should they be displayed? → A: By ID ascending (1, 2, 3...) - matches creation order

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and View Tasks (Priority: P1)

As a user, I want to add new tasks and view my task list so that I can track what I need to do.

**Why this priority**: This is the foundational MVP - without the ability to create and view tasks, the application has no value. These two features together form the minimum viable product.

**Independent Test**: Can be fully tested by launching the app, adding a task with title and description, then viewing the task list to verify the task appears with correct details and a unique ID.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I select "Add Task" and provide a title and description, **Then** the task is created with a unique ID, status "pending", and I receive confirmation
2. **Given** I have created multiple tasks, **When** I select "View Tasks", **Then** I see all tasks listed with their ID, title, description, and status
3. **Given** no tasks exist, **When** I select "View Tasks", **Then** I see a message indicating the task list is empty
4. **Given** the application is running, **When** I add a task with only a title (no description), **Then** the task is created successfully with an empty description

---

### User Story 2 - Mark Tasks Complete (Priority: P2)

As a user, I want to mark tasks as complete so that I can track my progress and distinguish between pending and completed work.

**Why this priority**: Completion tracking is the core workflow of a todo app. Without this, users cannot distinguish between active and finished tasks, severely limiting usefulness.

**Independent Test**: Can be tested independently by creating tasks (P1 functionality), then marking them complete by ID and verifying their status changes from "pending" to "completed" in the task list.

**Acceptance Scenarios**:

1. **Given** I have a pending task with ID 1, **When** I select "Mark Complete" and enter ID 1, **Then** the task status changes to "completed" and I receive confirmation
2. **Given** I have multiple tasks with different statuses, **When** I view tasks, **Then** I can clearly see which tasks are pending vs completed
3. **Given** I try to mark a non-existent task ID as complete, **When** I enter the invalid ID, **Then** I receive an error message indicating the task was not found
4. **Given** a task is already marked complete, **When** I try to mark it complete again, **Then** the operation succeeds (idempotent) with appropriate feedback

---

### User Story 3 - Update Task Details (Priority: P2)

As a user, I want to update a task's title or description so that I can correct mistakes or refine task details as my understanding evolves.

**Why this priority**: Users need the ability to modify tasks after creation. This is essential for maintaining accurate task information but is lower priority than creation, viewing, and completion.

**Independent Test**: Can be tested independently by creating a task (P1), then updating its title and/or description by ID, and verifying the changes appear in the task list.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1, **When** I select "Update Task", enter ID 1, and provide a new title, **Then** the task title is updated and I receive confirmation
2. **Given** I have a task with ID 1, **When** I select "Update Task", enter ID 1, and provide a new description, **Then** the task description is updated
3. **Given** I have a task with ID 1, **When** I select "Update Task", enter ID 1, and provide both new title and description, **Then** both fields are updated
4. **Given** I try to update a non-existent task ID, **When** I enter the invalid ID, **Then** I receive an error message indicating the task was not found

---

### User Story 4 - Delete Tasks (Priority: P3)

As a user, I want to delete tasks so that I can remove tasks that are no longer relevant or were created by mistake.

**Why this priority**: Deletion is useful for cleanup but is the lowest priority feature. Users can work effectively with the app even without deletion capability by simply leaving irrelevant tasks marked as pending.

**Independent Test**: Can be tested independently by creating tasks (P1), then deleting them by ID and verifying they no longer appear in the task list.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1, **When** I select "Delete Task" and enter ID 1, **Then** the task is permanently removed from the list and I receive confirmation
2. **Given** I try to delete a non-existent task ID, **When** I enter the invalid ID, **Then** I receive an error message indicating the task was not found
3. **Given** I delete a task with ID 1, **When** I view my task list, **Then** the deleted task no longer appears
4. **Given** I have tasks with IDs 1, 2, 3 and I delete task 2, **When** I view tasks, **Then** tasks 1 and 3 remain in the list

---

### Edge Cases

- **Empty title**: System displays error "Title cannot be empty" and re-prompts for title while preserving any entered description
- **Non-numeric ID**: System displays error message and re-prompts for valid numeric ID
- **Extremely long text**: System enforces length limits (500 chars for title, 2000 chars for description) with truncation or rejection message
- **Rapid consecutive operations**: System handles each operation sequentially in memory without issues (single-user, no concurrency concerns)
- **Exit during operation**: User can exit at any time via menu option; current operation is abandoned (data lost as expected with in-memory storage)
- **Task display limits**: 0 tasks shows "No tasks found" message; 1-100 tasks display in single scrollable list; pagination not required for Phase 1
- **Special characters/unicode**: System accepts and preserves all UTF-8 characters in titles and descriptions
- **Memory limits**: System relies on Python/OS memory management; graceful degradation expected but not guaranteed for extreme cases (>1000 tasks)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a text-based menu interface with numbered options for each of the 5 core features
- **FR-002**: System MUST allow users to add tasks by providing a title (required) and description (optional)
- **FR-002a**: System MUST validate that title is not empty; if empty, display error "Title cannot be empty" and re-prompt while preserving description in memory
- **FR-003**: System MUST assign a unique ID to each task automatically using simple incrementing integers starting from 1
- **FR-004**: System MUST store all tasks in memory only (no file system or database persistence)
- **FR-005**: System MUST initialize each new task with status "pending" by default
- **FR-006**: System MUST allow users to view all tasks with their ID, title, description, and status displayed, sorted by ID in ascending order (creation order)
- **FR-007**: System MUST allow users to mark tasks as complete by specifying the task ID
- **FR-008**: System MUST allow users to update a task's title and/or description by specifying the task ID
- **FR-009**: System MUST allow users to delete tasks by specifying the task ID
- **FR-010**: System MUST validate user input and display actionable error messages for invalid operations
- **FR-011**: System MUST provide a clear way to exit the application (menu option or command)
- **FR-012**: System MUST handle errors gracefully without crashing (invalid IDs, malformed input, etc.)
- **FR-013**: System MUST display clear confirmation messages after successful operations
- **FR-014**: System MUST use only Python 3.13+ standard library (no external packages except UV for project management)
- **FR-015**: System MUST be runnable via the exact commands: `uv sync` followed by `uv run src/main.py`

### Key Entities

- **Task**: Represents a todo item with the following attributes:
  - **id**: Unique identifier (integer) - assigned automatically starting from 1 and incrementing, immutable
  - **title**: Task title (string, required, user-provided, updatable)
  - **description**: Task description (string, optional, user-provided, updatable)
  - **status**: Task completion state (string enum: "pending" or "completed", defaults to "pending", changeable via Mark Complete operation)

### Non-Functional Requirements

- **NFR-001**: Application MUST start in under 2 seconds on standard hardware
- **NFR-002**: All user operations (add, view, update, delete, mark complete) MUST complete in under 500ms
- **NFR-003**: Console interface MUST be intuitive for users unfamiliar with command-line applications
- **NFR-004**: Error messages MUST be actionable and beginner-friendly (no stack traces shown to users)
- **NFR-005**: Code MUST include type hints for all functions and methods
- **NFR-006**: Code MUST be readable with clear variable names and comments explaining non-obvious logic

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: New users can successfully add their first task within 30 seconds of launching the application
- **SC-002**: Users can view their complete task list with all details visible in a single screen or paginated view
- **SC-003**: All 5 core features (Add, View, Mark Complete, Update, Delete) work end-to-end without errors
- **SC-004**: Application handles at least 100 tasks in memory without performance degradation
- **SC-005**: Application never crashes from normal user input (invalid IDs, empty strings, special characters)
- **SC-006**: 90% of operations provide clear success or error feedback within 1 second
- **SC-007**: Users can complete a full task lifecycle (create → view → mark complete → view → delete) in under 2 minutes
- **SC-008**: Application setup works on first try following exact commands in README.md on Windows, Linux, and macOS with Python 3.13+ and UV installed

## Assumptions

- Users have Python 3.13+ and UV installed on their system
- Users are comfortable using a command-line interface
- Tasks do not need to persist between application sessions (in-memory only is acceptable)
- No concurrent user access required (single-user application)
- No authentication or user management needed
- Task IDs can be simple integers (starting from 1 and incrementing)
- English language only for UI and error messages
- Standard terminal/console environment (supports basic text output)
- No networking or external service dependencies required

## Out of Scope

- Data persistence (file system, database, cloud storage)
- Multi-user support or collaboration features
- Task priority levels, due dates, or categories
- Task search or filtering capabilities
- Undo/redo functionality
- Task import/export functionality
- Rich text formatting in task descriptions
- Keyboard shortcuts or advanced CLI features
- Configuration files or user preferences
- Logging to files (console output only)
- Task reminders or notifications
- Task dependencies or subtasks
- Batch operations (delete all, complete all, etc.)
- Task history or audit trail
- Internationalization or localization

## Dependencies

- **External**: UV package manager for Python project management
- **Internal**: Python 3.13+ standard library only
- **Platform**: Cross-platform (Windows, Linux, macOS) with Python 3.13+ support

## Risks and Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| User enters extremely long text causing memory issues | Medium | Low | Implement reasonable input length limits (e.g., 500 chars for title, 2000 for description) |
| Task ID collision if using simple incrementing integers | Low | Very Low | Use simple counter starting at 1; collision impossible with single-user in-memory storage |
| User unfamiliar with command-line interface gets confused | Medium | Medium | Provide numbered menu options, clear prompts, and example usage in README.md |
| Application crashes on invalid input | High | Medium | Implement comprehensive input validation with try-catch blocks and user-friendly error messages |
| Cross-platform compatibility issues with console I/O | Low | Low | Use standard Python input/print functions; test on all three platforms |

## Validation Criteria

This specification is ready for planning when:

- [ ] All user stories have clear acceptance scenarios
- [ ] All functional requirements are testable
- [ ] Success criteria are measurable and technology-agnostic
- [ ] No [NEEDS CLARIFICATION] markers remain
- [ ] Key entities are well-defined
- [ ] Assumptions and out-of-scope items are documented
- [ ] Edge cases are identified
