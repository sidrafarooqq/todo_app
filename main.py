from src.services.task_service import TaskService
from src.ui.console import ConsoleUI

def main():
    """
    Main entry point for the ToDo application.
    Initializes services and UI, then runs the main application loop.
    """
    task_service = TaskService()
    console_ui = ConsoleUI(task_service)

    while True:
        console_ui.display_menu()
        choice = input("Enter your choice: ").strip().lower() # Convert to lowercase for case-insensitivity

        if choice in ('1', 'add'):
            console_ui.prompt_add_task()
        elif choice in ('2', 'view'):
            tasks = task_service.get_all_tasks()
            console_ui.display_tasks(tasks)
        elif choice in ('3', 'update'):
            console_ui.prompt_update_task()
        elif choice in ('4', 'delete'):
            console_ui.prompt_delete_task()
        elif choice in ('5', 'toggle'):
            console_ui.prompt_toggle_status()
        elif choice in ('q', 'quit'):
            print("Exiting ToDo application. Goodbye!")
            break
        else:
            console_ui._display_error("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()