# Quickstart Guide: In-Memory Todo Console App

**Version**: Phase 1 (In-Memory)
**Date**: 2025-12-31

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.13 or higher**
   ```bash
   python --version  # Should show 3.13.0 or higher
   ```

2. **UV package manager**
   ```bash
   uv --version  # Should show UV version
   ```

   Don't have UV? Install it:
   ```bash
   # On macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # On Windows (PowerShell)
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

## Quick Setup (30 seconds)

1. **Clone or navigate to the project directory**:
   ```bash
   cd /path/to/todo-app
   ```

2. **Initialize environment with UV**:
   ```bash
   uv sync
   ```
   This creates a virtual environment and installs dependencies (none for Phase 1).

3. **Run the application**:
   ```bash
   uv run src/main.py
   ```

That's it! The application should start and display the main menu.

## First Run Example

When you run the application, you'll see:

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

Enter your choice (1-6):
```

### Example Session

**Add your first task**:
```
Enter your choice (1-6): 1

--- Add New Task ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✅ Task #1 created successfully!
```

**Add another task**:
```
Enter your choice (1-6): 1

--- Add New Task ---
Enter task title: Call dentist
Enter task description (optional, press Enter to skip):

✅ Task #2 created successfully!
```

**View all tasks**:
```
Enter your choice (1-6): 2

--- Task List ---
📝 2 tasks found

ID: 1 | Buy groceries | [pending]
   Description: Milk, eggs, bread

ID: 2 | Call dentist | [pending]
   Description: (none)
```

**Mark task complete**:
```
Enter your choice (1-6): 3

--- Mark Task Complete ---
Enter task ID to mark complete: 1

✅ Task #1 marked as completed!
```

**View updated list**:
```
Enter your choice (1-6): 2

--- Task List ---
📝 2 tasks found

ID: 1 | Buy groceries | [completed] ✓
   Description: Milk, eggs, bread

ID: 2 | Call dentist | [pending]
   Description: (none)
```

**Update a task**:
```
Enter your choice (1-6): 4

--- Update Task ---
Enter task ID to update: 2
Current title: Call dentist
Enter new title (press Enter to keep current): Schedule dentist appointment
Current description: (none)
Enter new description (press Enter to keep current): Friday 2pm - cleaning

✅ Task #2 updated successfully!
```

**Delete a task**:
```
Enter your choice (1-6): 5

--- Delete Task ---
Enter task ID to delete: 1

✅ Task #1 deleted successfully!
```

**Exit**:
```
Enter your choice (1-6): 6

Thanks for using Todo App! Goodbye! 👋
```

## Features Overview

### 1. Add Task
- Prompts for title (required, 1-500 characters)
- Prompts for description (optional, up to 2000 characters)
- Automatically assigns unique ID (starting from 1)
- Sets initial status to "pending"

**Validation**:
- Empty title → Shows error, re-prompts
- Title too long → Shows error with character count
- Description too long → Shows error with character count

### 2. View Tasks
- Displays all tasks sorted by ID (creation order)
- Shows ID, title, status, and description
- Empty list → Shows "No tasks found" message

### 3. Mark Task Complete
- Prompts for task ID
- Changes status from "pending" to "completed"
- Idempotent (marking complete again has no effect)

**Validation**:
- Invalid ID → Shows error, lists valid IDs
- Non-numeric input → Shows error, re-prompts

### 4. Update Task
- Prompts for task ID
- Allows updating title and/or description
- Press Enter to keep current value

**Validation**:
- Empty new title → Shows error, re-prompts
- Title/description too long → Shows error
- Invalid ID → Shows error

### 5. Delete Task
- Prompts for task ID
- Permanently removes task from list
- ID not reused (gaps in ID sequence acceptable)

**Validation**:
- Invalid ID → Shows error

## Common Tasks

### Create Multiple Tasks Quickly
Just keep selecting option 1 repeatedly. Press Ctrl+C to cancel during input and return to menu.

### Filter by Status
Phase 1 doesn't have filtering. View all tasks (option 2) and visually scan for pending/completed status.

### Edit a Task's Title
Use Update Task (option 4), enter new title, press Enter to skip description.

### Edit Only Description
Use Update Task (option 4), press Enter to skip title, enter new description.

### Recover Deleted Task
Not possible - deletion is permanent. Task data is in-memory only (lost on exit).

## Input Validation Examples

### Empty Title
```
Enter task title:

❌ Error: Title cannot be empty. Please enter a title.
Enter task title:
```

### Title Too Long
```
Enter task title: [501 characters]

❌ Error: Title too long (501 chars). Maximum 500 characters allowed.
Enter task title:
```

### Invalid Task ID
```
Enter task ID to mark complete: abc

❌ Error: Please enter a valid number.
Enter task ID to mark complete:
```

### Non-Existent ID
```
Enter task ID to delete: 999

❌ Error: Task with ID 999 not found. Use 'View Tasks' to see valid IDs.
```

## Edge Cases

### Special Characters and Unicode
Fully supported! Try adding tasks with emojis, accents, or non-English characters:
```
Enter task title: Café meeting ☕ at 3pm
Enter task description: Discuss 项目 progress 🚀
```

### Rapid Operations
The app handles each operation sequentially. No issues with quick inputs.

### Exit During Input
Press Ctrl+C at any prompt to return to the main menu (current operation cancelled).

### View with 100+ Tasks
Works fine. All tasks displayed in a single scrollable list.

## Important Notes

### ⚠️ Data Not Saved
**All tasks are stored in memory only**. When you exit the application:
- All tasks are lost
- No files are created
- No database is used

This is by design for Phase 1. Start fresh each time you run the app.

### Cross-Platform
The application works identically on:
- **Windows** (Command Prompt, PowerShell, Windows Terminal)
- **Linux** (bash, zsh, any terminal)
- **macOS** (Terminal, iTerm2)

### Performance
- Startup: <2 seconds
- Operations: <500ms each
- Handles 100+ tasks without slowdown

## Troubleshooting

### "Python 3.13 not found"
Ensure Python 3.13+ is installed and in your PATH:
```bash
python --version
# or
python3 --version
```

### "uv: command not found"
Install UV package manager (see Prerequisites above).

### "ModuleNotFoundError"
Run `uv sync` from the project root directory to set up the environment.

### Application Won't Start
Check you're in the correct directory:
```bash
ls src/main.py  # Should exist
uv run src/main.py  # Run from project root
```

### Unicode Characters Not Displaying
Ensure your terminal supports UTF-8 encoding. Most modern terminals do by default.

## Next Steps

After trying the quickstart:

1. **Read the full specification**: See `specs/todo-app/spec.md` for complete feature details
2. **Review the implementation plan**: See `specs/todo-app/plan.md` for architecture decisions
3. **Explore the data model**: See `specs/todo-app/data-model.md` for entity structure
4. **Check the constitution**: See `.specify/memory/constitution.md` for project principles

## Support

For issues or questions:
- Review the specification in `specs/todo-app/spec.md`
- Check the implementation plan in `specs/todo-app/plan.md`
- See `CLAUDE.md` for the complete development workflow with Claude Code

---

**Happy task tracking!** 📝✅
