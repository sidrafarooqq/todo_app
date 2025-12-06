<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- List of modified principles:
  - [PRINCIPLE_1_NAME] -> I. Clean Code and Separation of Concerns
  - [PRINCIPLE_2_NAME] -> II. Comprehensive and Isolated Testing
  - [PRINCIPLE_3_NAME] -> III. Spec-Driven Development (SDD)
  - [PRINCIPLE_4_NAME] -> IV. Modern Python and Tooling
  - [PRINCIPLE_5_NAME] -> V. Clear, Consistent, and Actionable Documentation
  - [PRINCIPLE_6_NAME] -> VI. Robust Error Handling
- Added sections:
  - Project Structure
  - Development Workflow
- Removed sections: None
- Templates requiring updates: None
- Follow-up TODOs: None
-->
# Todo In-Memory Console App Constitution

## Core Principles

### I. Clean Code and Separation of Concerns
Code must be written for readability and maintainability. Follow SOLID principles and ensure a clear separation between business logic, data handling, and presentation layers. Components must be small, focused, and unit-testable.

### II. Comprehensive and Isolated Testing
Every functional unit MUST have corresponding unit tests. Tests must be independent and repeatable. Mocks and stubs should be used to isolate components and ensure that tests focus on a single unit of behavior. Code coverage should be monitored to identify untested areas.

### III. Spec-Driven Development (SDD)
All development work MUST begin with a specification (`spec.md`). The spec defines the "what" and "why," and must be approved before implementation begins. The development process follows a `spec -> plan -> tasks -> code` flow.

### IV. Modern Python and Tooling
The project MUST use Python 3.13 or newer. All code MUST include type hints. `uv` is the designated tool for package and virtual environment management. Standard formatting (`black`, `ruff`) and linting tools will be enforced automatically.

### V. Clear, Consistent, and Actionable Documentation
All public functions, classes, and modules must have clear docstrings explaining their purpose, arguments, and return values. The `README.md` will serve as the single source of truth for project setup and usage. The `constitution.md` file will serve as the single source of truth for development decisions.

### VI. Robust Error Handling
The application must handle errors gracefully. Use specific exceptions for different error conditions. Avoid catching generic `Exception`. Provide clear error messages to the user.

## Project Structure
- `/src`: Main application source code.
- `/specs-history`: Archive of all specifications and related design documents.
- `/tests`: All unit and integration tests.
- `constitution.md`: This document.
- `README.md`: Setup, installation, and usage instructions.
- `GEMINI.md`: Specific instructions for interacting with the Gemini agent.

## Development Workflow
All changes are introduced via Pull Requests (PRs). A PR must be linked to a task derived from an approved spec. All automated checks (linting, testing) must pass before a PR can be merged. Code reviews are required.

## Governance
This constitution is the highest authority on development standards. Any deviation requires a formal amendment to this document. Amendments are proposed via a PR and require team consensus. All development artifacts (specs, code, reviews) must align with these principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-06 | **Last Amended**: 2025-12-06
