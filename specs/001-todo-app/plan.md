# Implementation Plan: In-Memory Todo Console App

**Branch**: `main` (Phase 1 - no feature branch)
**Date**: 2025-12-31
**Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/todo-app/spec.md`

## Summary

Build a command-line todo application that stores tasks in memory (no persistence). The application provides 5 core features through an intuitive numbered menu interface: Add Task, View Tasks, Mark Complete, Update Task, and Delete Task. Implementation uses Python 3.13+ standard library only, with UV for project management.

**Primary requirement**: Demonstrate spec-driven, agentic development with Claude Code following strict constitution principles.

**Technical approach**: Simple in-memory data structure (list of Task objects) with integer ID counter, console-based menu loop, comprehensive input validation, and beginner-friendly error messages.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory list (no persistence - data lost on exit)
**Testing**: Manual testing via interactive console (no automated test framework for Phase 1)
**Target Platform**: Cross-platform (Windows, Linux, macOS) via Python 3.13+
**Project Type**: Single console application
**Performance Goals**: <2s startup, <500ms per operation, 100+ tasks without degradation
**Constraints**: No external packages (except UV for project management), no file I/O, no networking
**Scale/Scope**: Educational demo - single user, 5 features, in-memory only

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Educational Clarity
- ✅ README.md with exact setup commands (`uv sync` → `uv run src/main.py`)
- ✅ CLAUDE.md documenting complete Claude Code workflow
- ✅ Code readable with clear variable names, type hints, beginner-friendly comments
- ✅ Error messages actionable ("Title cannot be empty" not "ValueError")

### II. Engineering Accuracy
- ✅ Python 3.13+ only (no backwards compatibility)
- ✅ Standard library only (no external packages except UV)
- ✅ Exactly 5 features: Add, View, Mark Complete, Update, Delete
- ✅ Task entity: title (string), description (string), status (pending|completed), id (integer)
- ✅ In-memory storage only (no persistence)
- ✅ No external API calls or networking
- ✅ Type hints throughout

### III. Practical Applicability
- ✅ Setup: `uv sync` → `uv run src/main.py`
- ✅ All 5 features testable end-to-end
- ✅ Numbered menu interface (1. Add Task, 2. View Tasks, etc.)
- ✅ Input validation prevents crashes
- ✅ Exit option clearly available

### IV. Spec-Driven Development
- ✅ specs/todo-app/ folder exists with spec.md
- ✅ All features traceable to spec.md requirements (FR-001 to FR-015)
- ✅ Implementation via Claude Code only (no manual coding)

### V. Ethical Responsibility
- ✅ No external data collection or telemetry
- ✅ No API calls to external services
- ✅ In-memory storage only
- ✅ No file system access beyond reading application code

### VI. Reproducibility & Open Knowledge
- ✅ Public GitHub repository (assumed)
- ✅ Reproducible via UV + Python 3.13+
- ✅ All files version-controlled

### VII. Zero Broken State
- ✅ Main branch always working (feature development on main for Phase 1)
- ✅ No crashes on normal usage (comprehensive input validation)
- ✅ All commits include working code

**Gate Status**: ✅ PASS - All constitutional requirements met by design

## Project Structure

### Documentation (this feature)

```text
specs/todo-app/
├── spec.md                # Feature specification (complete)
├── plan.md                # This file (/sp.plan command output)
├── data-model.md          # Phase 1 output (entity definitions)
├── quickstart.md          # Phase 1 output (setup and usage guide)
└── checklists/
    └── requirements.md    # Specification quality checklist (complete)
```

### Source Code (repository root)

```text
/
├── src/
│   ├── __init__.py        # Package marker (empty)
│   ├── main.py            # Entry point with menu loop
│   ├── models.py          # Task class definition
│   ├── storage.py         # TaskManager class (in-memory storage)
│   ├── operations.py      # CRUD operations (add, view, update, delete, mark_complete)
│   └── ui.py              # UI helpers (display_menu, get_input, show_message)
│
├── pyproject.toml         # UV project configuration
├── README.md              # Setup and usage instructions
├── CLAUDE.md              # Claude Code workflow documentation
└── .gitignore             # Standard Python gitignore
```

**Structure Decision**: Single project layout with modular separation of concerns. Main loop in `main.py`, data model in `models.py`, business logic in `operations.py`, storage in `storage.py`, UI helpers in `ui.py`. This keeps each file focused and testable while remaining simple for an educational demo.

## Complexity Tracking

> **No violations** - All constitutional requirements met without exceptions.

## Phase 0: Research & Technology Decisions

### Decision 1: Task Storage Approach

**Question**: How to store tasks in memory?

**Options Considered**:

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| List of dictionaries | Simple, no classes needed | No type safety, manual validation | ❌ Rejected |
| List of dataclasses | Type hints, auto __init__ | Mutable by default, less control | ✅ **Chosen** |
| List of Task class instances | Full control, explicit methods | More boilerplate | Alternative |

**Decision**: Use dataclass for Task entity
- Python 3.13+ native dataclass support with type hints
- Automatic __init__, __repr__, __eq__
- Explicit field definitions match spec requirements
- Educational value: demonstrates modern Python patterns

**Rationale**: Dataclasses provide type safety without excessive boilerplate, aligning with "Engineering Accuracy" (type hints throughout) and "Educational Clarity" (clear, readable code).

### Decision 2: ID Generation Strategy

**Question**: How to generate unique integer IDs?

**Options Considered**:

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| Simple counter (1, 2, 3...) | Simple, predictable, user-friendly | Gaps if tasks deleted | ✅ **Chosen** |
| UUID integers (hash-based) | No collisions | Not user-friendly to type | ❌ Rejected |
| Timestamp-based | Sortable by creation | Collision risk | ❌ Rejected |

**Decision**: Simple incrementing counter starting from 1
- Matches spec clarification: "Simple incrementing integers starting from 1"
- User-friendly (type "1" not "47382" to reference task)
- No collision risk (single-user, in-memory, counter never decrements)

**Rationale**: Spec explicitly clarified this approach. Deleted task IDs create gaps (e.g., 1, 2, 4, 5 after deleting 3), which is acceptable per "Practical Applicability" principle.

### Decision 3: Input Validation Strategy

**Question**: How to validate user input without crashes?

**Options Considered**:

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| Try-except around all input | Catches all errors | Can hide bugs | ✅ **Chosen with care** |
| Pre-validation with regex | Explicit constraints | Complex patterns | Secondary approach |
| Type checking before operations | Clear error messages | Repetitive code | Complementary |

**Decision**: Multi-layer validation
1. **Input layer**: Try-except for input() to catch Ctrl+C, EOF
2. **Type layer**: Check if ID input is numeric before int() conversion
3. **Business layer**: Validate title not empty, length limits (500/2000 chars)
4. **Data layer**: Verify task exists before operations

**Rationale**: Aligns with "Zero Broken State" (never crash) and "Educational Clarity" (actionable error messages). Each layer has specific, testable responsibility.

### Decision 4: Menu Loop Architecture

**Question**: How to structure the main application loop?

**Decision**: While-true loop with menu dispatch
```python
while True:
    display_menu()
    choice = get_user_choice()
    if choice == "1": add_task()
    elif choice == "2": view_tasks()
    elif choice == "3": mark_complete()
    elif choice == "4": update_task()
    elif choice == "5": delete_task()
    elif choice == "6": break  # Exit
    else: show_error("Invalid choice")
```

**Rationale**:
- Simple, readable pattern
- Easy to extend (add features by adding elif)
- Clear exit condition (choice == "6")
- Matches "Educational Clarity" principle

### Decision 5: Error Message Format

**Question**: How to format error messages for beginners?

**Decision**: Structured error messages with context and action
- Format: "❌ Error: [what went wrong]. [What to do next]"
- Examples:
  - "❌ Error: Title cannot be empty. Please enter a title."
  - "❌ Error: Task with ID 5 not found. Use 'View Tasks' to see valid IDs."
  - "❌ Error: Title too long (520 chars). Maximum 500 characters allowed."

**Rationale**: Matches spec requirement for "actionable and beginner-friendly" error messages (NFR-004).

## Phase 1: Design & Data Model

### Entity: Task

**Purpose**: Represents a single todo item

**Attributes**:
- `id: int` - Unique identifier (auto-assigned, immutable, starts at 1)
- `title: str` - Task title (required, 1-500 chars, updatable)
- `description: str` - Task description (optional, 0-2000 chars, updatable, defaults to "")
- `status: str` - Completion state ("pending" | "completed", defaults to "pending")

**Invariants**:
- ID never changes after creation
- ID always positive integer
- Title never empty string
- Status only "pending" or "completed"
- Title max 500 chars, description max 2000 chars

**State Transitions**:
```
pending --[mark_complete]--> completed
completed --[mark_complete]--> completed (idempotent)
```

No reverse transition (completed → pending) in Phase 1.

**Implementation** (data-model.md will detail):
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    status: str = "pending"

    def mark_complete(self) -> None:
        self.status = "completed"

    def update(self, title: str | None = None, description: str | None = None) -> None:
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            if len(title) > 500:
                raise ValueError("Title too long (max 500 chars)")
            self.title = title
        if description is not None:
            if len(description) > 2000:
                raise ValueError("Description too long (max 2000 chars)")
            self.description = description
```

### Component: TaskManager

**Purpose**: Manages in-memory task storage and ID generation

**Responsibilities**:
- Store tasks in a list
- Generate unique IDs (simple counter)
- Provide CRUD operations
- Find tasks by ID

**Interface**:
```python
class TaskManager:
    def __init__(self) -> None: ...
    def add_task(self, title: str, description: str = "") -> Task: ...
    def get_task(self, task_id: int) -> Task | None: ...
    def get_all_tasks(self) -> list[Task]: ...
    def delete_task(self, task_id: int) -> bool: ...
```

### Component: Operations

**Purpose**: Business logic for each menu operation

**Functions**:
- `add_task_flow(manager: TaskManager) -> None` - Prompt user, validate, create task
- `view_tasks_flow(manager: TaskManager) -> None` - Display all tasks sorted by ID
- `mark_complete_flow(manager: TaskManager) -> None` - Prompt for ID, mark complete
- `update_task_flow(manager: TaskManager) -> None` - Prompt for ID and updates
- `delete_task_flow(manager: TaskManager) -> None` - Prompt for ID, delete task

Each flow function handles:
1. User input prompts
2. Validation with re-prompting
3. Manager operation call
4. Success/error feedback

### Component: UI Helpers

**Purpose**: Reusable UI functions for consistent UX

**Functions**:
- `display_menu() -> None` - Show numbered menu options
- `get_input(prompt: str) -> str` - Safe input with Ctrl+C handling
- `get_int_input(prompt: str) -> int | None` - Get integer with validation
- `show_success(message: str) -> None` - Display success message
- `show_error(message: str) -> None` - Display error message
- `display_task(task: Task) -> None` - Format and print task details
- `display_task_list(tasks: list[Task]) -> None` - Display all tasks

## Integration Plan

### Phase 1: Project Setup
**Goal**: Initialize project structure and UV environment

**Steps**:
1. Create project structure:
   ```bash
   mkdir -p src
   touch src/__init__.py src/main.py src/models.py src/storage.py src/operations.py src/ui.py
   ```
2. Initialize UV project:
   ```bash
   uv init --python 3.13
   ```
3. Create pyproject.toml with metadata:
   ```toml
   [project]
   name = "todo-app"
   version = "0.1.0"
   requires-python = ">=3.13"
   ```
4. Test environment:
   ```bash
   uv sync
   uv run python --version  # Should show 3.13+
   ```

**Acceptance**: `uv sync` completes without errors, Python 3.13+ confirmed

### Phase 2: Task Data Model
**Goal**: Implement Task entity and validation

**Steps**:
1. Implement Task dataclass in `src/models.py`:
   - Fields: id, title, description, status
   - Method: mark_complete()
   - Method: update(title, description)
   - Validation in update method
2. Add type hints throughout
3. Add docstrings explaining each method

**Acceptance**: Task object can be created, updated, marked complete

### Phase 3: In-Memory Storage
**Goal**: Implement TaskManager for storage and ID generation

**Steps**:
1. Implement TaskManager in `src/storage.py`:
   - Private list to store tasks
   - Counter for next ID (starts at 1)
   - add_task() - increment counter, create Task, append to list
   - get_task(id) - find by ID, return None if not found
   - get_all_tasks() - return sorted by ID ascending
   - delete_task(id) - remove from list, return success boolean
2. Add type hints and docstrings

**Acceptance**: Can add tasks, retrieve by ID, get all tasks sorted, delete tasks

### Phase 4: UI Helpers
**Goal**: Implement reusable UI functions

**Steps**:
1. Implement UI functions in `src/ui.py`:
   - display_menu() - print numbered menu (1-6 options)
   - get_input() - wrap input() with try-except for Ctrl+C
   - get_int_input() - validate numeric input, re-prompt on error
   - show_success/show_error - formatted messages with ✅/❌
   - display_task() - format: "ID: 1 | Title | [pending/completed]"
   - display_task_list() - handle empty list, show count
2. Test with sample data

**Acceptance**: Menu displays correctly, input handling graceful, messages formatted

### Phase 5: Core Operations - Add & View (P1 MVP)
**Goal**: Implement Add Task and View Tasks (foundational features)

**Steps**:
1. Implement `add_task_flow()` in `src/operations.py`:
   - Prompt for title (with empty validation and re-prompt)
   - Prompt for description (optional, allow empty)
   - Call manager.add_task()
   - Show success with task ID
2. Implement `view_tasks_flow()`:
   - Get all tasks from manager
   - If empty, show "No tasks found"
   - Otherwise, display count and list
3. Wire up in main.py menu (choices 1 and 2)

**Acceptance**: Can add tasks with validation, view tasks displays correctly, empty list handled

### Phase 6: Mark Complete Operation (P2)
**Goal**: Implement Mark Task Complete feature

**Steps**:
1. Implement `mark_complete_flow()` in `src/operations.py`:
   - Prompt for task ID (integer validation)
   - Get task from manager
   - If not found, show error with valid ID hint
   - Call task.mark_complete()
   - Show success message
2. Wire up in main.py menu (choice 3)
3. Update display to clearly show status (pending vs completed)

**Acceptance**: Can mark tasks complete by ID, errors handled gracefully, status visible in list

### Phase 7: Update Operation (P2)
**Goal**: Implement Update Task feature

**Steps**:
1. Implement `update_task_flow()` in `src/operations.py`:
   - Prompt for task ID
   - Get task from manager
   - If not found, show error
   - Prompt for new title (press Enter to keep current)
   - Prompt for new description (press Enter to keep current)
   - Call task.update() with non-None values
   - Handle validation errors (empty title, length limits)
   - Show success message
2. Wire up in main.py menu (choice 4)

**Acceptance**: Can update title and/or description, validation works, current values preserved

### Phase 8: Delete Operation (P3)
**Goal**: Implement Delete Task feature

**Steps**:
1. Implement `delete_task_flow()` in `src/operations.py`:
   - Prompt for task ID
   - Call manager.delete_task(id)
   - If not found, show error
   - Show success message confirming deletion
2. Wire up in main.py menu (choice 5)

**Acceptance**: Can delete tasks by ID, deleted tasks no longer appear in list

### Phase 9: Main Application Loop
**Goal**: Implement entry point with menu loop

**Steps**:
1. Implement main() in `src/main.py`:
   - Create TaskManager instance
   - Print welcome message
   - While loop with menu dispatch
   - Handle exit (choice 6)
   - Handle invalid choices
   - Catch unexpected errors with graceful message
2. Add `if __name__ == "__main__":` guard

**Acceptance**: Application runs via `uv run src/main.py`, menu loop works, exit clean

### Phase 10: Input Validation & Error Handling Polish
**Goal**: Add comprehensive validation and error handling

**Steps**:
1. Add length validation for title (500 chars) and description (2000 chars)
2. Test with edge cases:
   - Empty title (should re-prompt)
   - Very long text (should show error with length)
   - Non-numeric ID (should re-prompt)
   - Invalid ID (should show helpful error)
   - Special characters and unicode (should work)
3. Add error handling for Ctrl+C (graceful exit)
4. Test rapid operations (should handle without issues)

**Acceptance**: All edge cases from spec handled correctly, no crashes

### Phase 11: UX Polish
**Goal**: Improve user experience with clear prompts and feedback

**Steps**:
1. Add clear prompts with examples:
   - "Enter task title: "
   - "Enter task description (optional, press Enter to skip): "
   - "Enter task ID to mark complete: "
2. Add operation summaries:
   - "✅ Task #3 marked as complete"
   - "✅ Task #5 deleted successfully"
   - "📝 3 tasks found"
3. Add visual separators between operations
4. Test complete user workflows

**Acceptance**: Application feels polished, prompts clear, feedback visible

### Phase 12: Documentation
**Goal**: Create README.md and CLAUDE.md

**Steps**:
1. Create README.md:
   - Project description
   - Prerequisites (Python 3.13+, UV)
   - Setup commands (exact: `uv sync` → `uv run src/main.py`)
   - Usage examples with screenshots
   - Feature list (5 features)
2. Create CLAUDE.md:
   - Complete Claude Code workflow
   - Commands used (/sp.constitution, /sp.specify, /sp.clarify, /sp.plan)
   - Spec-driven development process
   - Lessons learned

**Acceptance**: New users can set up and run the app following README.md

## Testing Strategy

### Manual Testing Workflow

Since Phase 1 has no automated test framework (per constitution), testing is manual via interactive console.

**Setup**:
```bash
uv sync
uv run src/main.py
```

### Test Case 1: Add and View Tasks (P1 MVP)
**Goal**: Verify core functionality

**Steps**:
1. Start application
2. Select "1. Add Task"
3. Enter title: "Buy groceries"
4. Enter description: "Milk, eggs, bread"
5. Verify success message shows task ID 1
6. Select "1. Add Task" again
7. Enter title: "Call dentist"
8. Enter description: "" (empty)
9. Verify success message shows task ID 2
10. Select "1. Add Task" again
11. Enter title: "Finish project report"
12. Enter description: "Include charts and summary"
13. Verify success message shows task ID 3
14. Select "2. View Tasks"
15. Verify 3 tasks displayed in order (ID 1, 2, 3)
16. Verify all details correct (titles, descriptions, status = pending)

**Expected Result**: All 3 tasks created and displayed correctly

### Test Case 2: Empty Title Validation
**Goal**: Verify title validation per spec clarification

**Steps**:
1. Select "1. Add Task"
2. Enter title: "" (empty)
3. Verify error: "❌ Error: Title cannot be empty. Please enter a title."
4. Re-prompted for title
5. Enter title: "Valid task"
6. Enter description: "Test description"
7. Verify task created successfully

**Expected Result**: Empty title rejected, re-prompt works, preserves description

### Test Case 3: Mark Task Complete (P2)
**Goal**: Verify status change functionality

**Steps**:
1. Ensure tasks exist (from Test Case 1)
2. Select "3. Mark Task Complete"
3. Enter ID: 1
4. Verify success message
5. Select "2. View Tasks"
6. Verify task ID 1 shows status = "completed"
7. Verify tasks 2 and 3 still "pending"

**Expected Result**: Task 1 marked complete, others unchanged

### Test Case 4: Mark Complete - Invalid ID
**Goal**: Verify error handling for non-existent task

**Steps**:
1. Select "3. Mark Task Complete"
2. Enter ID: 999
3. Verify error: "❌ Error: Task with ID 999 not found. Use 'View Tasks' to see valid IDs."
4. Returned to main menu

**Expected Result**: Helpful error message, no crash

### Test Case 5: Update Task (P2)
**Goal**: Verify update functionality

**Steps**:
1. Select "4. Update Task"
2. Enter ID: 2
3. Prompt for new title - enter: "Schedule dentist appointment"
4. Prompt for new description - press Enter (keep current)
5. Verify success message
6. Select "2. View Tasks"
7. Verify task 2 has updated title, original description

**Expected Result**: Title updated, description preserved

### Test Case 6: Delete Task (P3)
**Goal**: Verify deletion functionality

**Steps**:
1. Select "5. Delete Task"
2. Enter ID: 2
3. Verify success message
4. Select "2. View Tasks"
5. Verify only tasks 1 and 3 remain
6. Verify task 2 not in list

**Expected Result**: Task 2 deleted, IDs 1 and 3 remain (gaps in IDs acceptable)

### Test Case 7: Long Text Validation
**Goal**: Verify length limits (500/2000 chars)

**Steps**:
1. Select "1. Add Task"
2. Enter title: [string of 501 characters]
3. Verify error: "❌ Error: Title too long (501 chars). Maximum 500 characters allowed."
4. Re-prompted for title
5. Enter valid title
6. Enter description: [string of 2001 characters]
7. Verify error: "❌ Error: Description too long (2001 chars). Maximum 2000 characters allowed."
8. Re-prompted for description

**Expected Result**: Length limits enforced with clear error messages

### Test Case 8: Special Characters and Unicode
**Goal**: Verify UTF-8 support per edge case spec

**Steps**:
1. Select "1. Add Task"
2. Enter title: "Café meeting ☕ at 3pm"
3. Enter description: "Discuss 项目 progress and next steps 🚀"
4. Verify success
5. Select "2. View Tasks"
6. Verify special characters and emojis display correctly

**Expected Result**: All UTF-8 characters preserved and displayed

### Test Case 9: Display with 0 Tasks
**Goal**: Verify empty state handling

**Steps**:
1. Delete all tasks (or start fresh app)
2. Select "2. View Tasks"
3. Verify message: "No tasks found" (or similar)

**Expected Result**: Empty state handled gracefully

### Test Case 10: Exit Application
**Goal**: Verify clean exit

**Steps**:
1. Select "6. Exit"
2. Verify application terminates cleanly
3. Restart application
4. Verify no tasks (in-memory, data lost as expected)

**Expected Result**: Clean exit, no persistence (as designed)

### Test Case 11: Non-Numeric ID Input
**Goal**: Verify ID validation

**Steps**:
1. Select "3. Mark Task Complete"
2. Enter ID: "abc"
3. Verify error message and re-prompt
4. Enter ID: "1.5"
5. Verify error message and re-prompt
6. Enter ID: "1"
7. Verify operation proceeds

**Expected Result**: Non-numeric input rejected gracefully

### Test Case 12: Complete Task Lifecycle
**Goal**: Verify full workflow per SC-007 (under 2 minutes)

**Steps** (timed):
1. Start app
2. Add task: "Test task" / "Description"
3. View tasks (verify ID)
4. Mark task complete
5. View tasks (verify status changed)
6. Delete task
7. View tasks (verify empty or task removed)

**Expected Result**: Complete lifecycle works, <2 minutes total

## Risk Mitigation

### Risk 1: Input Validation Failures

**Threat**: User input bypasses validation, causing crashes or data corruption

**Mitigation**:
- Multi-layer validation (input, type, business, data layers)
- Try-except blocks around all user input
- Explicit type checking before conversions (check isnumeric() before int())
- Re-prompting on invalid input instead of crashing
- Length limits enforced at both UI and model layers

**Testing**:
- Test Case 2 (empty title)
- Test Case 7 (long text)
- Test Case 11 (non-numeric ID)

**Acceptance**: No crashes on any invalid input

### Risk 2: ID Collision

**Threat**: Duplicate task IDs created, causing data integrity issues

**Mitigation**:
- Simple counter that only increments (never decrements)
- Counter persists in TaskManager instance
- Deleted task IDs leave gaps (don't reuse)
- Single-user, in-memory design prevents concurrent ID generation

**Testing**:
- Test Case 6 (delete creates gaps, not reused)
- Add 10 tasks, delete 5 randomly, add 5 more - verify IDs sequential without reuse

**Acceptance**: IDs always unique, never collide

### Risk 3: State Corruption

**Threat**: Operations leave data in inconsistent state

**Mitigation**:
- Task dataclass enforces invariants (status only pending|completed)
- Update method validates before modifying
- Manager operations atomic (single list operation)
- No partial updates (either succeeds or errors without change)

**Testing**:
- Test Case 5 (update preserves description when only title changed)
- Attempt invalid update, verify task unchanged
- Mark complete twice (idempotent), verify single status change

**Acceptance**: Data never in invalid state, operations atomic

### Risk 4: Memory Exhaustion

**Threat**: Large number of tasks consumes excessive memory

**Mitigation**:
- Length limits (500/2000 chars) prevent individual task bloat
- SC-004 targets 100+ tasks (reasonable for demo)
- No automated testing - edge case of >1000 tasks deferred
- Rely on Python/OS memory management for extreme cases

**Testing**:
- Manual test with 100 tasks (verify no slowdown)
- Optional: Stress test with 1000 tasks (expected to work, not guaranteed)

**Acceptance**: 100+ tasks work without degradation

### Risk 5: Cross-Platform I/O Issues

**Threat**: Console input/output differs across Windows/Linux/macOS

**Mitigation**:
- Use standard Python input() and print() (cross-platform)
- Avoid platform-specific features (colorama, curses)
- UTF-8 encoding for special characters
- Test on all 3 platforms per SC-008

**Testing**:
- Test Case 8 (unicode) on Windows, Linux, macOS
- Verify menu displays correctly on all platforms

**Acceptance**: Works identically on all supported platforms

## Architectural Decisions

### Decision Record 1: Dataclass vs Plain Class

**Context**: Need to define Task entity

**Decision**: Use dataclass with explicit methods

**Rationale**:
- Automatic __init__, __repr__, __eq__ reduces boilerplate
- Type hints built-in (matches Engineering Accuracy principle)
- Mutable by design (allows update operations)
- Educational value for modern Python patterns

**Alternatives Rejected**:
- Plain class: Too much boilerplate for simple data structure
- NamedTuple: Immutable, doesn't support update operations
- Dict: No type safety, violates type hints requirement

### Decision Record 2: Single vs Multiple Files

**Context**: How to structure source code

**Decision**: 5 Python files (main, models, storage, operations, ui)

**Rationale**:
- Separation of concerns (data, storage, logic, UI, entry point)
- Each file <200 lines (readable)
- Easier to test and maintain
- Demonstrates good code organization for educational purposes

**Alternatives Rejected**:
- Single file: Would exceed 500+ lines, hard to navigate
- More files: Over-engineering for 5 features

### Decision Record 3: Error Handling Strategy

**Context**: How to handle errors without crashing

**Decision**: Try-except + validation + re-prompting

**Rationale**:
- Zero Broken State principle (never crash)
- Educational Clarity principle (actionable error messages)
- Re-prompting keeps user in flow (don't force restart)

**Alternatives Rejected**:
- Let exceptions propagate: Violates Zero Broken State
- Silent failure: Violates Educational Clarity

## Next Steps

This plan is complete and ready for task generation:

```bash
/sp.tasks
```

The `/sp.tasks` command will convert this plan into actionable, dependency-ordered tasks organized by user story (P1, P2, P3) for incremental implementation.

**Estimated Implementation**: 12 phases × ~30 minutes each = ~6 hours of focused development time (for reference only, no timeline commitments per constitution).
