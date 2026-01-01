<!--
  SYNC IMPACT REPORT
  ==================
  Version change: [UNVERSIONED] → 1.0.0

  Modified principles:
  - All principles newly defined from template

  Added sections:
  - All seven core principles (Educational Clarity, Engineering Accuracy, Practical Applicability,
    Spec-Driven Development, Ethical Responsibility, Reproducibility & Open Knowledge, Zero Broken State)
  - Development Standards
  - Workflow Requirements
  - Governance

  Removed sections: N/A (initial version)

  Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (constitution check section will reference all 7 principles)
  - ✅ .specify/templates/spec-template.md (requirements must align with principles)
  - ✅ .specify/templates/tasks-template.md (task categorization includes test-first, incremental delivery)

  Follow-up TODOs: None

  Rationale for 1.0.0 (MAJOR):
  - Initial constitution defining complete governance and principles for the project
-->

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Educational Clarity

Every aspect of this project MUST be immediately understandable and reproducible by developers of all skill levels.

**Requirements**:
- README.md MUST include exact setup commands with copy-paste examples
- CLAUDE.md MUST document the complete Claude Code workflow with explicit step-by-step instructions
- All code MUST be readable with clear variable names and logical structure
- Comments MUST explain "why" for non-obvious logic (not "what" the code does)
- All error messages MUST be actionable and user-friendly

**Rationale**: This project serves as a demonstration of spec-driven development. Educational clarity ensures the methodology can be learned and replicated by others.

### II. Engineering Accuracy

All technical implementations MUST adhere to strict standards without exception.

**Requirements**:
- Python 3.13+ ONLY (no backwards compatibility required)
- Standard library ONLY (except UV for package/project management)
- Exactly 5 features MUST be implemented: Add Task, Delete Task, Update Task, View Tasks, Mark Task Complete
- Every Task entity MUST have: title (string), description (string), status (pending|completed), unique ID (integer or UUID)
- NO persistence layer (in-memory storage only)
- NO external API calls or network operations
- Type hints MUST be used throughout

**Rationale**: Constraints force focus on fundamentals. By limiting dependencies and scope, we demonstrate that quality software can be built with minimal complexity.

### III. Practical Applicability

The application MUST be runnable immediately with zero ambiguity.

**Requirements**:
- Setup MUST work with exactly: `uv sync` followed by `uv run src/main.py`
- All 5 features MUST be testable end-to-end with example tasks
- The console interface MUST be intuitive (numbered menus, clear prompts, visible feedback)
- Input validation MUST prevent crashes from normal usage patterns
- Exit/quit options MUST be clearly available

**Rationale**: A demo that doesn't work is worthless. Every user must be able to run and verify the application independently.

### IV. Spec-Driven Development

All implementation MUST be traceable to specifications generated and approved before coding.

**Requirements**:
- A `specs/` folder MUST exist with complete specification files
- Every feature MUST reference its specification document
- All implementation MUST be performed via Claude Code (no manual coding)
- Specification documents MUST include: spec.md, plan.md, tasks.md
- Changes to requirements MUST update specifications first, then code

**Rationale**: This project demonstrates agentic, spec-driven development. Bypassing specs defeats the educational purpose and invalidates the methodology.

### V. Ethical Responsibility

The application MUST be safe, transparent, and privacy-respecting.

**Requirements**:
- NO external data collection or telemetry
- NO API calls to external services
- In-memory storage ONLY (data lost on exit is expected behavior)
- NO file system access beyond reading application code
- All code MUST be open source and auditable

**Rationale**: Educational tools must be trustworthy. Users should understand exactly what the code does without hidden behavior.

### VI. Reproducibility & Open Knowledge

Anyone MUST be able to recreate this project from scratch with documented steps.

**Requirements**:
- Public GitHub repository MUST be the source of truth
- All dependencies MUST be reproducible via `uv sync`
- Python 3.13+ MUST be the only system prerequisite (beyond UV)
- All files MUST be version-controlled (no .gitignore for core files)
- Instructions MUST include OS-specific notes if needed (Windows/Linux/Mac)

**Rationale**: Open knowledge sharing requires reproducibility. If setup fails for any user, the project has failed its educational mission.

### VII. Zero Broken State

The main branch MUST always contain fully functional, runnable code.

**Requirements**:
- NO commits that break the application's ability to start
- NO crashes on normal usage paths (invalid input handled gracefully)
- All commits MUST include working code (work-in-progress goes to feature branches)
- Feature branches MUST be tested before merging to main
- Broken tests MUST be fixed before merging (if tests exist)

**Rationale**: A broken main branch destroys credibility. Users must always be able to clone and run the project successfully.

## Development Standards

### Code Quality

- **Readability First**: Code clarity over cleverness
- **Standard Library Only**: No `pip install` beyond UV tooling
- **Type Safety**: Full type hints on functions and methods
- **Error Handling**: Graceful degradation, no silent failures
- **Single Responsibility**: Each function does one thing well

### Testing Standards (If Implemented)

Testing is OPTIONAL for this phase. If tests are added:
- Tests MUST use Python's standard `unittest` or `pytest` (if added as dev dependency via UV)
- All 5 features MUST have corresponding test coverage
- Tests MUST be runnable via a single command documented in README.md

### Documentation Standards

- **README.md**: Setup, usage, features list
- **CLAUDE.md**: Claude Code workflow and commands used
- **Inline Comments**: For non-obvious logic only
- **Specs Documentation**: Complete feature specifications in `specs/`

## Workflow Requirements

### Spec-First Process

1. **Specification**: Define feature in `specs/<feature>/spec.md`
2. **Planning**: Create architecture in `specs/<feature>/plan.md`
3. **Task Breakdown**: Generate implementation tasks in `specs/<feature>/tasks.md`
4. **Implementation**: Claude Code executes tasks via `/sp.implement` or manual task execution
5. **Validation**: Verify feature works as specified
6. **Commit**: Commit only working code to version control

### Feature Implementation Order

Features MUST be implemented as prioritized user stories:
1. **Add Task** (P1 - MVP foundation)
2. **View Tasks** (P1 - MVP validation)
3. **Mark Complete** (P2 - Core workflow)
4. **Update Task** (P2 - Edit capability)
5. **Delete Task** (P3 - Cleanup capability)

### Branching Strategy

- `main`: Always production-ready, working code
- `feature/<feature-name>`: Work-in-progress for specific features
- Feature branches merge to `main` only when fully functional

## Governance

### Constitutional Authority

This constitution supersedes all other development practices. When conflicts arise between this document and any other guidance, this constitution takes precedence.

### Amendment Process

1. Amendments MUST be proposed with clear rationale
2. Changes MUST update `CONSTITUTION_VERSION` following semantic versioning:
   - **MAJOR**: Backward-incompatible principle changes (e.g., removing a core principle)
   - **MINOR**: New principles or sections added
   - **PATCH**: Clarifications, wording improvements, typo fixes
3. Amendments MUST update `LAST_AMENDED_DATE` to current date (ISO format: YYYY-MM-DD)
4. Amendment MUST include a Sync Impact Report documenting changes

### Compliance Verification

- All pull requests MUST verify compliance with relevant principles
- Constitution violations MUST be justified in writing (documented in plan.md "Complexity Tracking" section)
- Unjustified complexity MUST be rejected
- Claude Code MUST use CLAUDE.md for runtime development guidance

### Version History

**Version**: 1.0.0
**Ratified**: 2025-12-31
**Last Amended**: 2025-12-31

**1.0.0 (2025-12-31)**: Initial constitution defining seven core principles for Todo In-Memory Python Console App demonstrating spec-driven agentic development with Claude Code.
