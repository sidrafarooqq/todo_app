---
id: 3
title: Create Implementation Plan for Mark Complete Incomplete Feature
stage: plan
date: 2025-12-06
surface: agent
model: gemini-1.5-flash
feature: mark-complete-incomplete-feature
branch: 006-mark-complete-incomplete-feature
user: null
command: /sp.plan
labels: [plan, feature-implementation]
links:
  spec: specs/006-mark-complete-incomplete-feature/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/006-mark-complete-incomplete-feature/plan.md
tests: []
---

## Prompt

```text
---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/powershell/setup-plan.ps1 -Json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType gemini`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage: 
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.plan Based on the constitution and all specifications, create a detailed implementation plan:

**Project Structure:**
todo-app/
├── constitution.md
├── specs-history/
│   ├── 001-add-task.md
│   ├── 002-view-tasks.md
│   ├── 003-update-task.md
│   ├── 004-delete-task.md
│   └── 005-mark-complete.md
├── src/
│   ├── init.py
│   ├── main.py
│   ├── models/
│   │   ├── init.py
│   │   └── task.py
│   ├── services/
│   │   ├── init.py
│   │   └── task_service.py
│   └── ui/
│       ├── init.py
│       └── console.py
├── tests/
├── README.md
├── CLAUDE.md
└── pyproject.toml

**Implementation Order:**
1. Setup project structure with UV
2. Create Task model (data class)
3. Create TaskService (business logic)
4. Create Console UI (user interface)
5. Integrate all components in main.py
6. Add error handling
7. Testing and documentation

**Module Breakdown:**
- **models/task.py**: Task data class with ID, title, description, status, timestamps
- **services/task_service.py**: CRUD operations, in-memory storage (list/dict)
- **ui/console.py**: Command parsing, user input/output, menu display
- **main.py**: Application entry point, command loop

**Dependencies:**
- No external dependencies required (use standard library)
- UV for package management
- Python 3.13+ built-in features

**Testing Strategy:**
- Unit tests for Task model
- Unit tests for TaskService
- Integration tests for complete workflows

Create a detailed step-by-step implementation plan.
```

## Response snapshot

I have successfully generated the implementation plan for the "mark complete/incomplete" feature.

**Plan Completion Report:**
- **Branch**: `006-mark-complete-incomplete-feature`
- **Implementation Plan Path**: `specs/006-mark-complete-incomplete-feature/plan.md`
- **Generated Artifacts**: The file `specs/006-mark-complete-incomplete-feature/plan.md` has been updated with the detailed implementation plan.

The planning phase is now complete.

## Outcome

- ✅ Impact: Detailed implementation plan for the mark complete/incomplete feature created, incorporating clarifications.
- 🧪 Tests: N/A (Planning phase, no tests run)
- 📁 Files: Created/Modified `specs/006-mark-complete-incomplete-feature/plan.md`.
- 🔁 Next prompts: N/A
- 🧠 Reflection: Successfully generated a comprehensive plan based on the clarified specification and project constitution.

## Evaluation notes (flywheel)

- Failure modes observed: None during this `/sp.plan` execution.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A

```