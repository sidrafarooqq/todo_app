# Tasks: Mark Complete Incomplete Feature

**Input**: Design documents from `/specs/006-mark-complete-incomplete-feature/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Test tasks will be included as requested implicitly by the implementation plan and constitution.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure as specified in plan.md
- [ ] T002 Initialize Python project with `uv` (create `pyproject.toml`)
- [ ] T003 Setup `.gitignore` for Python projects in `.gitignore`
- [ ] T004 [P] Create empty `__init__.py` files in `src/`, `src/models/`, `src/services/`, `src/ui/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create `Task` dataclass in `src/models/task.py` with fields: `id` (int), `title` (str), `description` (str), `status` (bool), `created_at` (datetime), `updated_at` (datetime)
- [x] T006 Add `__str__` method to `Task` dataclass for display in `src/models/task.py`
- [x] T007 Implement validation methods for `Task` properties in `src/models/task.py`

---

## Phase 3: User Story 1 - Mark Task Complete/Incomplete (Priority: P1) 🎯 MVP

**Goal**: As a user, I want to be able to toggle the completion status of a task so that I can keep track of my progress.

**Independent Test**: Verify that an existing task's status can be toggled between complete and incomplete, and that attempting to toggle a non-existent task yields an appropriate error.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T008 [P] [US1] Write unit tests for `Task` model in `tests/unit/test_task.py` (creation, `__str__`, validation)
- [x] T009 [P] [US1] Write unit tests for `TaskService` methods (initial `add_task`, `get_task_by_id`, `toggle_status`) in `tests/unit/test_task_service.py`
- [x] T010 [P] [US1] Write integration test for adding, toggling, and viewing a task in `tests/integration/test_workflow.py`
- [x] T011 [P] [US1] Write integration test for error handling when toggling a non-existent task in `tests/integration/test_error_handling.py`

### Implementation for User Story 1

- [x] T012 [US1] Create `TaskService` class in `src/services/task_service.py`
- [x] T013 [US1] Implement `add_task(title: str, description: str)` method with incrementing ID generation in `src/services/task_service.py`
- [x] T014 [US1] Implement `get_task_by_id(task_id: int)` method to retrieve a task from the in-memory dictionary in `src/services/task_service.py`
- [x] T015 [US1] Implement `toggle_status(task_id: int)` method to flip task status in `src/services/task_service.py`
- [x] T016 [US1] Implement `get_all_tasks()` method to return all tasks in `src/services/task_service.py`
- [x] T017 [US1] Create `ConsoleUI` class in `src/ui/console.py`
- [x] T018 [US1] Implement `display_menu()` method in `src/ui/console.py`
- [x] T019 [US1] Implement `prompt_add_task()` method in `src/ui/console.py`
- [x] T020 [US1] Implement `display_tasks(tasks: List[Task])` method in `src/ui/console.py`
- [x] T021 [US1] Implement `prompt_toggle_status()` method in `src/ui/console.py`
- [x] T022 [US1] Implement input validation helpers (e.g., for task ID) in `src/ui/console.py`
- [x] T023 [US1] Implement error display methods in `src/ui/console.py`
- [x] T024 [US1] Create `main.py` application entry point
- [x] T025 [US1] Initialize `TaskService` and `ConsoleUI` in `main.py`
- [x] T026 [US1] Implement main application loop with command routing (alias-based `todo <command> <args>`) in `main.py`
- [x] T027 [US1] Implement exit functionality for the application loop in `main.py`

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T028 Write `README.md` with project setup, installation, and usage instructions
- [x] T029 Add docstrings to all public functions, methods, and classes in `src/models/`, `src/services/`, `src/ui/`
- [x] T030 Add type hints throughout the codebase in `src/`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/UI logic
- Core implementation before integration

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All tests for User Story 1 marked [P] can run in parallel
- Polish tasks T029 and T030 can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
- [ ] T008 [P] [US1] Write unit tests for `Task` model in `tests/unit/test_task.py`
- [ ] T009 [P] [US1] Write unit tests for `TaskService` methods (initial `add_task`, `get_task_by_id`, `toggle_status`) in `tests/unit/test_task_service.py`
- [ ] T010 [P] [US1] Write integration test for adding, toggling, and viewing a task in `tests/integration/test_workflow.py`
- [ ] T011 [P] [US1] Write integration test for error handling when toggling a non-existent task in `tests/integration/test_error_handling.py`
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Polish (Final Phase)

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
3. Story completes and integrates independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
