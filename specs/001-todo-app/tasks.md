# Tasks: In-Memory Todo Console App

**Input**: Design documents from `/specs/todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md

**Tests**: Phase 1 has no automated tests (manual testing only per constitution)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

**Git Workflow**: Every task MUST start with a new branch from main and end with a PR merged to main.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions
- Every task starts with new branch from main
- Every task ends with PR merged to main after testing

## Path Conventions

- **Single project**: `src/`, `specs/` at repository root
- Paths shown below use absolute paths from repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

**Duration**: 30-45 minutes total

**Git Workflow Example**:
```bash
git checkout main && git pull
git checkout -b todo/T001-project-structure
# ... work on task ...
git add -A && git commit -m "T001: Create project structure"
git push -u origin todo/T001-project-structure
# Create PR, get approval, merge to main
git checkout main && git branch -d todo/T001-project-structure
```

### Tasks

- [ ] T001 Create project structure and initialize UV environment in root directory
  - **Branch**: `todo/T001-project-structure`
  - **Duration**: 15 min
  - **Actions**:
    1. Create directories: `mkdir -p src specs/todo-app`
    2. Create empty Python files: `touch src/__init__.py src/main.py src/models.py src/storage.py src/operations.py src/ui.py`
    3. Initialize UV: `uv init --python 3.13`
    4. Create pyproject.toml with:
       ```toml
       [project]
       name = "todo-app"
       version = "0.1.0"
       requires-python = ">=3.13"
       ```
    5. Create .gitignore with Python patterns
  - **Acceptance**: `uv sync` completes without errors, Python 3.13+ confirmed via `uv run python --version`, all files exist
  - **Test Command**: `uv sync && uv run python --version`
  - **Expected Output**: "Python 3.13.x"

- [ ] T002 [P] Create Task dataclass model in src/models.py
  - **Branch**: `todo/T002-task-model`
  - **Duration**: 15 min
  - **Actions**:
    1. Import dataclass from dataclasses
    2. Define Task with fields: id (int), title (str), description (str = ""), status (str = "pending")
    3. Add mark_complete() method setting status to "completed"
    4. Add update(title, description) method with validation:
       - Title cannot be empty (after strip)
       - Title max 500 chars
       - Description max 2000 chars
    5. Add type hints throughout
    6. Add docstrings for class and methods
  - **Acceptance**: Can create Task(1, "Test"), call mark_complete(), call update() with validation working
  - **Test Command**: `uv run python -c "from src.models import Task; t = Task(1, 'Test'); t.mark_complete(); print(t.status)"`
  - **Expected Output**: "completed"

- [ ] T003 [P] Implement TaskManager storage in src/storage.py
  - **Branch**: `todo/T003-task-manager`
  - **Duration**: 15 min
  - **Actions**:
    1. Import Task from src.models
    2. Create TaskManager class with:
       - __init__(): Initialize empty _tasks list and _next_id = 1
       - add_task(title, description=""): Create Task, increment ID, append, return Task
       - get_task(task_id): Find by ID, return Task or None
       - get_all_tasks(): Return sorted by ID ascending
       - delete_task(task_id): Remove from list, return bool success
    3. Add type hints for all methods
    4. Add docstrings
  - **Acceptance**: Can add tasks, retrieve by ID, get all sorted, delete tasks
  - **Test Command**: `uv run python -c "from src.storage import TaskManager; m = TaskManager(); t = m.add_task('Test'); print(m.get_task(1).title)"`
  - **Expected Output**: "Test"

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

**Duration**: 30 minutes total

### Tasks

- [ ] T004 [P] Create UI helper functions in src/ui.py
  - **Branch**: `todo/T004-ui-helpers`
  - **Duration**: 20 min
  - **Actions**:
    1. Implement display_menu(): Print numbered menu (1-6 options)
    2. Implement get_input(prompt): Wrap input() with try-except for Ctrl+C, return str
    3. Implement get_int_input(prompt): Get numeric input, validate, re-prompt on error, return int or None
    4. Implement show_success(message): Print "✅ " + message
    5. Implement show_error(message): Print "❌ Error: " + message
    6. Implement display_task(task): Format task as "ID: X | Title | [status]"
    7. Implement display_task_list(tasks): Handle empty list ("No tasks found"), show count and list
    8. Add type hints and docstrings
  - **Acceptance**: All functions callable with expected formats
  - **Test Command**: `uv run python -c "from src.ui import show_success; show_success('Test')"`
  - **Expected Output**: "✅ Test"

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Implement Add Task and View Tasks features - the foundational MVP

**Independent Test**: Launch app, add task with title "Buy groceries" and description "Milk, eggs", verify task appears in list with ID 1 and status "pending"

**Duration**: 45-60 minutes total

### Implementation for User Story 1

- [ ] T005 [US1] Implement add_task_flow in src/operations.py
  - **Branch**: `todo/T005-add-task-flow`
  - **Duration**: 20 min
  - **Actions**:
    1. Import TaskManager, UI functions
    2. Create add_task_flow(manager: TaskManager) -> None
    3. Prompt for title with get_input("Enter task title: ")
    4. Validate title not empty (strip and check), re-prompt if empty with show_error("Title cannot be empty. Please enter a title.")
    5. Check title length ≤ 500 chars, show error if exceeded
    6. Prompt for description with get_input("Enter task description (optional, press Enter to skip): ")
    7. Check description length ≤ 2000 chars
    8. Call manager.add_task(title, description)
    9. Show success with task ID: show_success(f"Task #{task.id} created successfully!")
    10. Add type hints and docstring
  - **Acceptance**: Can prompt for title/description, validate empty title with re-prompt, create task, show success
  - **Test Command**: Manual - run app, try empty title, then valid title with description
  - **Expected**: Empty title shows error and re-prompts; valid input creates task with success message

- [ ] T006 [US1] Implement view_tasks_flow in src/operations.py
  - **Branch**: `todo/T006-view-tasks-flow`
  - **Duration**: 15 min
  - **Actions**:
    1. Create view_tasks_flow(manager: TaskManager) -> None
    2. Call manager.get_all_tasks()
    3. If empty list, use show_error-like message "No tasks found"
    4. Otherwise, print header "--- Task List ---"
    5. Print count: f"📝 {len(tasks)} tasks found\n"
    6. For each task, call display_task(task) with description on next line
    7. Add type hints and docstring
  - **Acceptance**: Empty list shows "No tasks found", tasks display with ID, title, status, description
  - **Test Command**: Manual - run app, view with 0 tasks, add task, view again
  - **Expected**: Empty shows message; populated shows count and task details

- [ ] T007 [US1] Wire Add and View to main menu loop in src/main.py
  - **Branch**: `todo/T007-main-menu-loop`
  - **Duration**: 20 min
  - **Actions**:
    1. Import TaskManager, operations, ui functions
    2. Create main() function
    3. Create TaskManager instance
    4. Print welcome message "========================================\n   📝 Todo App - In-Memory Console\n========================================"
    5. Create while True loop:
       - Call display_menu() (menu with 1. Add Task, 2. View Tasks, 3-5 placeholders, 6. Exit)
       - Get choice with get_input("Enter your choice (1-6): ")
       - If "1": call add_task_flow(manager)
       - If "2": call view_tasks_flow(manager)
       - If "6": print "Thanks for using Todo App! Goodbye! 👋" and break
       - Else: show_error("Invalid choice. Please enter 1-6.")
    6. Add if __name__ == "__main__": main()
    7. Wrap in try-except for unexpected errors
  - **Acceptance**: App runs via `uv run src/main.py`, menu displays, options 1 and 2 work, option 6 exits cleanly
  - **Test Command**: `uv run src/main.py`
  - **Expected**: Menu appears, can add tasks (option 1), view tasks (option 2), exit (option 6)

**Checkpoint**: At this point, User Story 1 (MVP) should be fully functional and testable independently

**MVP Test Scenario**:
```bash
uv run src/main.py
# Select 1 (Add Task)
# Title: "Buy groceries"
# Description: "Milk, eggs, bread"
# Expected: "✅ Task #1 created successfully!"
# Select 2 (View Tasks)
# Expected: Shows task with ID 1, title, description, status "pending"
# Select 6 (Exit)
# Expected: Clean exit with goodbye message
```

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Implement Mark Task Complete feature for status tracking

**Independent Test**: Create task via US1, mark it complete by ID, verify status changes from "pending" to "completed" in task list

**Duration**: 20-25 minutes total

### Implementation for User Story 2

- [ ] T008 [US2] Implement mark_complete_flow in src/operations.py
  - **Branch**: `todo/T008-mark-complete-flow`
  - **Duration**: 15 min
  - **Actions**:
    1. Create mark_complete_flow(manager: TaskManager) -> None
    2. Print header "--- Mark Task Complete ---"
    3. Get task ID with get_int_input("Enter task ID to mark complete: ")
    4. If None (invalid input), return
    5. Get task with manager.get_task(task_id)
    6. If None, show_error(f"Task with ID {task_id} not found. Use 'View Tasks' to see valid IDs.")
    7. Call task.mark_complete()
    8. Show success: show_success(f"Task #{task_id} marked as completed!")
    9. Add type hints and docstring
  - **Acceptance**: Prompts for ID, validates numeric, finds task, marks complete, shows success or error
  - **Test Command**: Manual - add task, mark complete with valid ID, verify status changes
  - **Expected**: Valid ID changes status; invalid ID shows helpful error

- [ ] T009 [US2] Wire Mark Complete to main menu in src/main.py
  - **Branch**: `todo/T009-wire-mark-complete`
  - **Duration**: 10 min
  - **Actions**:
    1. Import mark_complete_flow
    2. Update menu display to show "3. Mark Task Complete" (replace placeholder)
    3. Add elif choice == "3": mark_complete_flow(manager) to loop
    4. Update display_task in ui.py to show ✓ symbol for completed tasks: "ID: X | Title | [completed] ✓"
  - **Acceptance**: Menu option 3 works, completed tasks show ✓ in list
  - **Test Command**: `uv run src/main.py`, add task, mark complete, view list
  - **Expected**: Status changes, ✓ appears in task list for completed tasks

**Checkpoint**: User Story 2 complete - can mark tasks complete independently of other features

**US2 Test Scenario**:
```bash
uv run src/main.py
# Add task (option 1): "Test task"
# View tasks (option 2): See ID 1, status "pending"
# Mark complete (option 3): Enter ID 1
# Expected: "✅ Task #1 marked as completed!"
# View tasks (option 2): See ID 1, status "completed ✓"
```

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Implement Update Task feature for editing title and description

**Independent Test**: Create task via US1, update title to "New title", verify change in task list

**Duration**: 25-30 minutes total

### Implementation for User Story 3

- [ ] T010 [US3] Implement update_task_flow in src/operations.py
  - **Branch**: `todo/T010-update-task-flow`
  - **Duration**: 20 min
  - **Actions**:
    1. Create update_task_flow(manager: TaskManager) -> None
    2. Print header "--- Update Task ---"
    3. Get task ID with get_int_input("Enter task ID to update: ")
    4. Get task or show error if not found
    5. Print current title: f"Current title: {task.title}"
    6. Get new title with get_input("Enter new title (press Enter to keep current): ")
    7. If new_title.strip(): validate length and empty, otherwise set new_title = None
    8. Print current description: f"Current description: {task.description or '(none)'}"
    9. Get new description with get_input("Enter new description (press Enter to keep current): ")
    10. If new_description not just whitespace: validate length, otherwise set to None
    11. Try task.update(new_title, new_description), catch ValueError and show_error
    12. Show success: show_success(f"Task #{task_id} updated successfully!")
    13. Add type hints and docstring
  - **Acceptance**: Can update title only, description only, or both; Enter keeps current; validation works
  - **Test Command**: Manual - add task, update title only, verify change; update description only, verify
  - **Expected**: Partial updates work, validation catches empty title/long text

- [ ] T011 [US3] Wire Update Task to main menu in src/main.py
  - **Branch**: `todo/T011-wire-update-task`
  - **Duration**: 10 min
  - **Actions**:
    1. Import update_task_flow
    2. Update menu display to show "4. Update Task"
    3. Add elif choice == "4": update_task_flow(manager) to loop
  - **Acceptance**: Menu option 4 works, updates persist in task list
  - **Test Command**: `uv run src/main.py`, add task, update it, view list
  - **Expected**: Updated values appear in task list

**Checkpoint**: User Story 3 complete - can update tasks independently

**US3 Test Scenario**:
```bash
uv run src/main.py
# Add task: "Original title" / "Original desc"
# Update task (option 4): ID 1
# New title: "Updated title" (Enter on description)
# Expected: "✅ Task #1 updated successfully!"
# View: Title changed, description unchanged
```

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P3)

**Goal**: Implement Delete Task feature for cleanup

**Independent Test**: Create tasks via US1, delete by ID, verify task no longer in list

**Duration**: 20-25 minutes total

### Implementation for User Story 4

- [ ] T012 [US4] Implement delete_task_flow in src/operations.py
  - **Branch**: `todo/T012-delete-task-flow`
  - **Duration**: 15 min
  - **Actions**:
    1. Create delete_task_flow(manager: TaskManager) -> None
    2. Print header "--- Delete Task ---"
    3. Get task ID with get_int_input("Enter task ID to delete: ")
    4. If None, return
    5. Call manager.delete_task(task_id)
    6. If True: show_success(f"Task #{task_id} deleted successfully!")
    7. If False: show_error(f"Task with ID {task_id} not found. Use 'View Tasks' to see valid IDs.")
    8. Add type hints and docstring
  - **Acceptance**: Deletes by ID, shows success or error, task removed from list
  - **Test Command**: Manual - add 3 tasks, delete middle one, verify IDs 1 and 3 remain (gap at 2)
  - **Expected**: Deleted task gone, other tasks intact, ID gaps acceptable

- [ ] T013 [US4] Wire Delete Task to main menu in src/main.py
  - **Branch**: `todo/T013-wire-delete-task`
  - **Duration**: 10 min
  - **Actions**:
    1. Import delete_task_flow
    2. Update menu display to show "5. Delete Task"
    3. Add elif choice == "5": delete_task_flow(manager) to loop
  - **Acceptance**: Menu option 5 works, deleted tasks no longer appear
  - **Test Command**: `uv run src/main.py`, add tasks, delete one, view list
  - **Expected**: Deleted task absent from list

**Checkpoint**: All user stories (US1-US4) now complete and independently functional

**US4 Test Scenario**:
```bash
uv run src/main.py
# Add 3 tasks (IDs 1, 2, 3)
# Delete task (option 5): ID 2
# Expected: "✅ Task #2 deleted successfully!"
# View tasks: Only IDs 1 and 3 appear (gap at ID 2)
```

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements and documentation

**Duration**: 30 minutes total

### Tasks

- [ ] T014 [P] Create README.md with setup and usage instructions
  - **Branch**: `todo/T014-readme`
  - **Duration**: 15 min
  - **Actions**:
    1. Create README.md at repository root
    2. Add project description
    3. Add prerequisites: Python 3.13+, UV
    4. Add exact setup commands:
       ```
       uv sync
       uv run src/main.py
       ```
    5. Add usage section with menu options explained
    6. Add feature list (5 features)
    7. Add example session
    8. Add note about in-memory storage (data lost on exit)
  - **Acceptance**: README complete with copy-paste setup commands, feature list, usage examples
  - **Test Command**: Follow README instructions from fresh clone
  - **Expected**: Setup works exactly as documented

- [ ] T015 [P] Create DEVELOPMENT_WORKFLOW.md documenting the Claude Code workflow
  - **Branch**: `todo/T015-claude-workflow`
  - **Duration**: 15 min
  - **Actions**:
    1. Create CLAUDE.md at repository root
    2. Document complete spec-driven workflow:
       - /sp.constitution → constitution.md created
       - /sp.specify → spec.md created
       - /sp.clarify → edge cases resolved
       - /sp.plan → plan.md, data-model.md, quickstart.md created
       - /sp.tasks → tasks.md created
       - Implementation via task execution
    3. List all generated artifacts in specs/todo-app/ and history/prompts/
    4. Add lessons learned section
    5. Add constitution principles followed
  - **Acceptance**: CLAUDE.md complete with full workflow, commands, artifacts, learnings
  - **Test Command**: Review document for completeness
  - **Expected**: Clear documentation of entire spec-driven development process

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion (T001, T002, T003) - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase (T004) - MVP priority
- **User Story 2 (Phase 4)**: Depends on Foundational phase (T004) - Can start after T004, works independently of US1
- **User Story 3 (Phase 5)**: Depends on Foundational phase (T004) - Can start after T004, works independently of US1/US2
- **User Story 4 (Phase 6)**: Depends on Foundational phase (T004) - Can start after T004, works independently of US1/US2/US3
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (T004) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (T004) - Independent (mark complete doesn't require add/view)
- **User Story 3 (P2)**: Can start after Foundational (T004) - Independent (update doesn't require other features)
- **User Story 4 (P3)**: Can start after Foundational (T004) - Independent (delete doesn't require other features)

**Note**: While user stories are technically independent after T004, practical testing requires US1 (Add/View) to create test data. However, each story's functionality is independently testable.

### Within Each User Story

- US1: T005 (add flow) and T006 (view flow) can be done in parallel → T007 (wire both to menu) sequential
- US2: T008 (mark complete flow) → T009 (wire to menu) sequential
- US3: T010 (update flow) → T011 (wire to menu) sequential
- US4: T012 (delete flow) → T013 (wire to menu) sequential

### Parallel Opportunities

- **After T001 (project structure)**:
  - T002 (Task model) and T003 (TaskManager) can run in parallel (different files)
- **After Foundational (T004)**:
  - All user story phases (3, 4, 5, 6) can start in parallel if team capacity allows
  - Each US has independent implementation path
- **Phase 7 (Polish)**:
  - T014 (README) and T015 (CLAUDE.md) can run in parallel (different files)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004) - CRITICAL
3. Complete Phase 3: User Story 1 (T005-T007)
4. **STOP and VALIDATE**: Test US1 independently
   ```bash
   uv run src/main.py
   # Add task, view task, verify working
   ```
5. Ready for demo/deployment if needed

### Incremental Delivery

1. Complete Setup + Foundational (T001-T004) → Foundation ready
2. Add User Story 1 (T005-T007) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (T008-T009) → Test independently → Deploy/Demo
4. Add User Story 3 (T010-T011) → Test independently → Deploy/Demo
5. Add User Story 4 (T012-T013) → Test independently → Deploy/Demo
6. Polish (T014-T015) → Final documentation
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. All complete Setup together (T001-T003)
2. Complete Foundational together (T004)
3. Once T004 done:
   - Developer A: User Story 1 (T005-T007) - MVP priority
   - Developer B: User Story 2 (T008-T009) - Start after T004
   - Developer C: User Story 3 (T010-T011) - Start after T004
   - Developer D: User Story 4 (T012-T013) - Start after T004
4. Stories complete and integrate independently via PRs
5. Both developers work on Polish (T014-T015) in parallel

---

## Git Workflow for Each Task

**MANDATORY process for every task**:

1. **Before starting**:
   ```bash
   git checkout main
   git pull origin main  # Ensure latest code
   git checkout -b todo/TXXX-short-description
   ```

2. **During work**:
   ```bash
   # Make changes
   git add -A
   git commit -m "TXXX: Clear description of changes"
   # Commit frequently (every logical chunk)
   ```

3. **Before PR**:
   ```bash
   # Test the task acceptance criteria
   uv sync  # If dependencies changed
   uv run src/main.py  # Manual testing
   # Ensure task acceptance criteria met
   ```

4. **Create PR**:
   ```bash
   git push -u origin todo/TXXX-short-description
   # Create PR on GitHub with:
   # Title: "TXXX: Task description"
   # Body: Acceptance criteria checklist, testing notes
   ```

5. **After merge**:
   ```bash
   git checkout main
   git pull origin main
   git branch -d todo/TXXX-short-description  # Delete local branch
   ```

**PR Review Checklist**:
- [ ] Code uses only Python standard library
- [ ] All acceptance criteria met
- [ ] Manual testing performed
- [ ] Type hints present
- [ ] Docstrings added
- [ ] No crashes on normal input
- [ ] Error messages beginner-friendly

---

## Notes

- Total: 15 tasks (12 implementation + 2 polish + 1 foundation)
- Duration: ~30 min average per task = ~7.5 hours total
- [P] markers indicate parallelizable tasks (different files, no dependencies)
- [US1-US4] markers track tasks to user stories for traceability
- All tasks have exact file paths and acceptance criteria
- Commit after each task completion
- Each task is independently testable
- Git workflow ensures main branch always working (Zero Broken State principle)

**Critical Path**: T001 → T002/T003 (parallel) → T004 → T005-T007 (MVP) → T008-T013 (features) → T014-T015 (docs)

**Recommended Order**: Follow numeric sequence (T001 → T015) for solo developer, or use parallel opportunities for team.
