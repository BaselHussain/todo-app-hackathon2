# Todo In-Memory Python Console App

A simple, educational todo management application built with Python 3.13+ demonstrating spec-driven development with Claude Code.

## Features

- **Add Task**: Create tasks with title and optional description
- **View Tasks**: Display all tasks with status indicators
- **Mark Complete**: Change task status from pending to completed
- **Update Task**: Edit task title and/or description
- **Delete Task**: Remove tasks permanently

## Prerequisites

- **Python 3.13+** ([Download](https://www.python.org/downloads/))
- **UV package manager** ([Installation](https://github.com/astral-sh/uv))

### Installing UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Quick Setup

```bash
# Navigate to project directory
cd /path/to/todo-app

# Initialize environment
uv sync

# Run the application
uv run src/main.py
```

## Usage

### Main Menu

```
========================================
   📝 Todo App - In-Memory Console
========================================

Main Menu:
  1. Add Task
  2. View Tasks
  3. Mark Task Complete
  4. Update Task
  5. Delete Task
  6. Exit
```

### Example Session

```bash
# Add a task
Enter your choice (1-6): 1
Enter task title: Buy groceries
Enter task description: Milk, eggs, bread
✅ Task #1 created successfully!

# View tasks
Enter your choice (1-6): 2
--- Task List ---
📝 1 task found

ID: 1 | Buy groceries | [pending]
   Description: Milk, eggs, bread

# Mark complete
Enter your choice (1-6): 3
Enter task ID to mark complete: 1
✅ Task #1 marked as completed!

# Exit
Enter your choice (1-6): 6
Thanks for using Todo App! Goodbye! 👋
```

## Input Validation

- **Title**: Required, 1-500 characters, cannot be empty
- **Description**: Optional, 0-2000 characters
- **Task ID**: Must be a positive integer

Invalid inputs trigger helpful error messages with re-prompting.

## Important Notes

### ⚠️ In-Memory Storage

All tasks are stored in memory only. When you exit:
- All tasks are lost
- No files are created
- No database is used

This is by design for Phase 1. Start fresh each time you run the app.

### Cross-Platform Compatible

Works on Windows, Linux, and macOS with identical behavior.

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point and menu loop
│   ├── models.py        # Task data model
│   ├── storage.py       # TaskManager (in-memory)
│   ├── operations.py    # Feature flows
│   └── ui.py            # UI helpers
├── .claude/
│   ├── agents/          # Specialized agents
│   └── skills/          # Reusable Python skills
├── specs/               # Design documentation
├── history/             # Development history
├── pyproject.toml       # Project configuration
└── README.md           # This file
```

## Development

See [DEVELOPMENT_WORKFLOW.md](./DEVELOPMENT_WORKFLOW.md) for the complete Claude Code workflow used to build this project.

## Constitution Principles

This project follows strict principles defined in `.specify/memory/constitution.md`:

1. **Educational Clarity**: Code readable by all skill levels
2. **Engineering Accuracy**: Python 3.13+, standard library only
3. **Practical Applicability**: Works immediately, zero ambiguity
4. **Spec-Driven Development**: All implementation traceable to specs
5. **Ethical Responsibility**: No data collection, fully transparent
6. **Reproducibility**: Anyone can recreate from scratch
7. **Zero Broken State**: Main branch always functional

## License

Open source - see project for details.

## Support

For questions or issues, review:
- Specification: `specs/001-todo-app/spec.md`
- Implementation Plan: `specs/001-todo-app/plan.md`
- Development Workflow: `DEVELOPMENT_WORKFLOW.md`
