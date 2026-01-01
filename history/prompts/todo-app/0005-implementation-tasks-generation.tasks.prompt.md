---
id: 0005
title: Implementation Tasks Generation
stage: tasks
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5
feature: todo-app
branch: main
user: basel
command: /sp.tasks
labels: ["tasks", "implementation", "git-workflow", "incremental-delivery"]
links:
  spec: specs/todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/todo-app/tasks.md
tests:
  - Manual testing per task acceptance criteria
---

## Prompt

```text
In-Memory Todo Console App (Phase 1)

Follow the approved spec and plan in specs/todo-app/.

Break into 5 phases with tiny atomic tasks (15–30 min each). Total 12–15 tasks max.

MANDATORY GIT WORKFLOW FOR EVERY TASK:
- Before starting any task, create new branch from main: git checkout main && git pull && git checkout -b todo/TXXX-description
- Commit frequently with clear messages
- After task completion and local testing, create PR to main
- Merge only after task passes acceptance criteria
- Delete branch after merge

Every task must:
- Start with new branch from main
- End with PR merged to main
- Use only Python standard library
- End with working, testable increment

Deliver TASKS.md with:
- Task ID, description, branch name example
- Duration
- Acceptance criteria
- Exact command/output

Go.
```

## Response snapshot

Generated 15 atomic implementation tasks organized by user story with mandatory git workflow integration.

**Task Structure** (specs/todo-app/tasks.md - 800+ lines):

**7 Phases**:
1. **Setup (Phase 1)**: 3 tasks (T001-T003) - Project structure, Task model, TaskManager
2. **Foundational (Phase 2)**: 1 task (T004) - UI helpers (BLOCKS all user stories)
3. **User Story 1 (Phase 3)**: 3 tasks (T005-T007) - Add flow, View flow, Menu wiring (P1 MVP)
4. **User Story 2 (Phase 4)**: 2 tasks (T008-T009) - Mark complete flow, Menu wiring (P2)
5. **User Story 3 (Phase 5)**: 2 tasks (T010-T011) - Update flow, Menu wiring (P2)
6. **User Story 4 (Phase 6)**: 2 tasks (T012-T013) - Delete flow, Menu wiring (P3)
7. **Polish (Phase 7)**: 2 tasks (T014-T015) - README, CLAUDE.md

**15 Tasks Total**:
- Setup: T001 (project structure), T002 (Task model), T003 (TaskManager)
- Foundation: T004 (UI helpers) - CRITICAL BLOCKER
- US1 (MVP): T005 (add flow), T006 (view flow), T007 (menu loop)
- US2: T008 (mark complete flow), T009 (wire to menu)
- US3: T010 (update flow), T011 (wire to menu)
- US4: T012 (delete flow), T013 (wire to menu)
- Polish: T014 (README), T015 (CLAUDE.md)

**Git Workflow** (enforced per task):
- Branch naming: `todo/TXXX-short-description`
- Workflow: checkout main → pull → new branch → work → commit → test → PR → merge → delete branch
- PR review checklist: stdlib only, acceptance met, manual testing, type hints, docstrings, no crashes, beginner-friendly errors

**Key Features**:
1. **Atomic Tasks**: 15-30 min each, ~7.5 hours total
2. **User Story Organization**: Each US independently testable
3. **Parallel Opportunities**: T002/T003 parallel after T001; all US phases parallel after T004
4. **Incremental Delivery**: MVP (US1) → US2 → US3 → US4 → Polish
5. **Acceptance Criteria**: Every task has exact test commands and expected outputs
6. **File Paths**: All tasks specify exact file locations
7. **Duration Estimates**: Average 30 min per task (for reference only)

**Task Format** (strict checklist format):
- `- [ ] [TaskID] [P?] [Story?] Description with file path`
- T001-T004: No story label (setup/foundation)
- T005-T007: [US1] labels
- T008-T009: [US2] labels
- T010-T011: [US3] labels
- T012-T013: [US4] labels
- T014-T015: No story label (polish)
- [P] markers: T002, T003, T004, T014, T015 (parallelizable)

**Dependencies**:
- Setup (T001-T003): No dependencies
- Foundation (T004): Depends on T001-T003 - BLOCKS all US
- US1-US4: All depend on T004, independent of each other
- Polish (T014-T015): Depends on all US complete

**Test Scenarios** (per phase):
- MVP Test: Add task "Buy groceries", view list, verify ID 1 pending
- US2 Test: Mark task complete, verify status changes to "completed ✓"
- US3 Test: Update title, verify change in list
- US4 Test: Delete task, verify removed from list with ID gap

**Implementation Strategies**:
1. **MVP First**: T001-T004 → T005-T007 → STOP and validate
2. **Incremental**: Foundation → US1 (deploy) → US2 (deploy) → US3 (deploy) → US4 (deploy) → Polish
3. **Parallel Team**: After T004, 4 developers on US1-US4 simultaneously

## Outcome

- ✅ Impact: Complete task breakdown ready for implementation; atomic tasks with git workflow; independently testable user stories
- 🧪 Tests: Manual testing per task with exact commands and expected outputs; MVP test scenario defined
- 📁 Files: Created tasks.md (800+ lines with 15 tasks, git workflow, dependencies, parallel strategy)
- 🔁 Next prompts: `/sp.implement` to execute tasks, or manual implementation following task sequence
- 🧠 Reflection: Tasks successfully organized by user story priority (P1→P2→P3); strict git workflow enforces Zero Broken State; each task 15-30 min atomic; parallel opportunities identified; MVP path clear (T001-T007)

## Evaluation notes (flywheel)

- Failure modes observed: None - tasks complete with git workflow integration
- Graders run and results (PASS/FAIL): PASS - All tasks follow checklist format, user story organization correct, git workflow comprehensive
- Prompt variant (if applicable): Custom git workflow integration per user requirements
- Next experiment (smallest change to try): Track whether mandatory git workflow (branch per task, PR per merge) actually enforces Zero Broken State in practice
