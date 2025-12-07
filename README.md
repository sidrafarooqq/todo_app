# ToDo In-Memory Console Application

This is a simple console-based ToDo application that allows users to manage their tasks. Tasks are stored in memory and are not persistent across application runs.

## Features

- Add new tasks with a title and optional description.
- View all active tasks.
- Toggle the completion status of a task (mark complete/incomplete).

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

- Python 3.13+
- `uv` for package management (recommended)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/todo-app.git
    cd todo-app
    ```

2.  **Create a virtual environment and install dependencies using `uv`:**
    ```bash
    uv venv
    source .venv/bin/activate # On Windows: .venv\Scripts\activate
    # No external dependencies currently, but good practice to setup
    # uv pip install -r requirements.txt # if you had a requirements.txt
    ```

### Usage

Run the application from the root directory:

```bash
python main.py
```

You will be presented with a menu:

```
--- ToDo Application Menu ---
1. Add Task
2. View Tasks
3. Toggle Task Status
4. Exit
----------------------------
Enter your choice:
```

-   **Add Task**: Choose `1`, then enter the title and description when prompted.
-   **View Tasks**: Choose `2` to see all current tasks and their statuses.
-   **Toggle Task Status**: Choose `3`, then enter the ID of the task you wish to toggle.
-   **Exit**: Choose `4` to quit the application.

## Development

### Project Structure

```
todo-app/
├── src/
│   ├── models/
│   │   └── task.py         # Defines the Task data structure
│   ├── services/
│   │   └── task_service.py # Manages task operations (add, view, toggle)
│   └── ui/
│       └── console.py      # Handles user input and output
├── main.py             # Application entry point
├── tests/              # Unit and integration tests
│   ├── unit/
│   │   ├── test_task.py
│   │   └── test_task_service.py
│   └── integration/
│       ├── test_error_handling.py
│       └── test_workflow.py
├── specs/              # Feature specifications and design documents
│   └── 006-mark-complete-incomplete-feature/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
└── pyproject.toml      # Project metadata and dependencies (if any)
```

### Running Tests

To run the tests, ensure your virtual environment is activated and `pytest` is installed:

```bash
uv pip install pytest
pytest
```

## Contributing

Please adhere to the project's [constitution](constitution.md).

## License

[Specify your license here, e.g., MIT License]

## Contact

[Your Name/Email or Project Contact]
