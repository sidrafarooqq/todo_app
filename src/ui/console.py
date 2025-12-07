from typing import List
from src.services.task_service import TaskService
from src.models.task import Task
from colorama import Fore, Style, init

class ConsoleUI:
    """
    Handles user interaction for the ToDo application.
    """
    def __init__(self, task_service: TaskService):
        """
        Initializes the ConsoleUI with a TaskService instance.
        """
        init(autoreset=True)  # Initialize colorama to autoreset styles
        self._task_service = task_service

    def display_menu(self):
        """
        Displays the main menu options to the user.
        """
        print(f"\n{Style.BRIGHT}{Fore.CYAN}--- ToDo Application Menu ---{Style.RESET_ALL}")
        print(f"{Fore.CYAN}1. Add Task (or 'add'){Style.RESET_ALL}")
        print(f"{Fore.CYAN}2. View Tasks (or 'view'){Style.RESET_ALL}")
        print(f"{Fore.CYAN}3. Update Task (or 'update'){Style.RESET_ALL}")
        print(f"{Fore.CYAN}4. Delete Task (or 'delete'){Style.RESET_ALL}")
        print(f"{Fore.CYAN}5. Toggle Task Status (or 'toggle'){Style.RESET_ALL}")
        print(f"{Fore.CYAN}6. Exit (or 'q'/'quit'){Style.RESET_ALL}")
        print(f"{Style.BRIGHT}{Fore.CYAN}----------------------------{Style.RESET_ALL}")

    def prompt_add_task(self):
        """
        Prompts the user for task details and adds a new task.
        """
        print(f"\n{Style.BRIGHT}{Fore.YELLOW}--- Add New Task ---{Style.RESET_ALL}")
        title = input(f"{Fore.YELLOW}Enter task title: {Style.RESET_ALL}")
        description = input(f"{Fore.YELLOW}Enter task description (optional): {Style.RESET_ALL}")
        try:
            task = self._task_service.add_task(title, description if description else None)
            print(f"{Fore.GREEN}Task '{task.title}' (ID: {task.id}) added successfully.{Style.RESET_ALL}")
        except ValueError as e:
            self._display_error(str(e))
        except Exception as e:
            self._display_error(f"An unexpected error occurred: {e}")

    def _get_colored_task_string(self, task: Task) -> str:
        """
        Returns a colored string representation of a task based on its status.
        """
        status_text = "✓" if task.status else " "
        status_color = Fore.GREEN if task.status else Fore.YELLOW
        
        if task.status:
            # Completed tasks: green, dim, strikethrough (if supported by terminal)
            return f"{status_color}{Style.DIM}[{status_text}] ID: {task.id} | Title: {task.title} | Description: {task.description or 'N/A'}{Style.RESET_ALL}"
        else:
            # Incomplete tasks: yellow, bright
            return f"{status_color}{Style.BRIGHT}[{status_text}] ID: {task.id} | Title: {task.title} | Description: {task.description or 'N/A'}{Style.RESET_ALL}"

    def display_tasks(self, tasks: List[Task]):
        """
        Displays a list of tasks to the user.
        """
        if not tasks:
            print(f"\n{Fore.YELLOW}No tasks to display.{Style.RESET_ALL}")
            return

        print(f"\n{Style.BRIGHT}{Fore.CYAN}--- Your Tasks ---{Style.RESET_ALL}")
        for task in tasks:
            print(self._get_colored_task_string(task))
        print(f"{Style.BRIGHT}{Fore.CYAN}------------------{Style.RESET_ALL}")

    def prompt_toggle_status(self):
        """
        Prompts the user for a task ID and toggles its status.
        """
        print(f"\n{Style.BRIGHT}{Fore.YELLOW}--- Toggle Task Status ---{Style.RESET_ALL}")
        try:
            task_id_str = input(f"{Fore.YELLOW}Enter task ID to toggle: {Style.RESET_ALL}")
            task_id = int(task_id_str)
            
            task = self._task_service.get_task_by_id(task_id)
            if not task:
                self._display_error(f"Task with ID {task_id} not found.")
                return

            task = self._task_service.toggle_status(task_id)
            if task:
                status_text = f"{Fore.GREEN}complete{Style.RESET_ALL}" if task.status else f"{Fore.YELLOW}incomplete{Style.RESET_ALL}"
                print(f"{Fore.GREEN}Task '{task.title}' (ID: {task.id}) marked as {status_text}.{Style.RESET_ALL}")
            else:
                self._display_error(f"Failed to toggle status for task with ID {task_id}.")
        except ValueError:
            self._display_error("Invalid input. Please enter a valid task ID (a number).")
        except Exception as e:
            self._display_error(f"An unexpected error occurred: {e}")

    def prompt_update_task(self):
        """
        Prompts the user for task ID, and new title/description to update a task.
        """
        print(f"\n{Style.BRIGHT}{Fore.YELLOW}--- Update Task ---{Style.RESET_ALL}")
        try:
            task_id_str = input(f"{Fore.YELLOW}Enter task ID to update: {Style.RESET_ALL}")
            task_id = int(task_id_str)
            
            task = self._task_service.get_task_by_id(task_id)
            if not task:
                self._display_error(f"Task with ID {task_id} not found.")
                return

            print(f"{Fore.YELLOW}Current Title: {task.title}{Style.RESET_ALL}")
            new_title = input(f"{Fore.YELLOW}Enter new title (leave blank to keep '{task.title}'): {Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Current Description: {task.description or 'N/A'}{Style.RESET_ALL}")
            new_description = input(f"{Fore.YELLOW}Enter new description (leave blank to keep '{task.description or 'N/A'}'): {Style.RESET_ALL}")

            updated_task = self._task_service.update_task(
                task_id,
                new_title if new_title else None,
                new_description if new_description else None
            )

            if updated_task:
                print(f"{Fore.GREEN}Task '{updated_task.title}' (ID: {updated_task.id}) updated successfully.{Style.RESET_ALL}")
            else:
                self._display_error(f"Failed to update task with ID {task_id}.") # Should not happen if task found
        except ValueError as e:
            self._display_error(str(e))
        except Exception as e:
            self._display_error(f"An unexpected error occurred: {e}")

    def prompt_delete_task(self):
        """
        Prompts the user for a task ID and deletes the task.
        """
        print(f"\n{Style.BRIGHT}{Fore.YELLOW}--- Delete Task ---{Style.RESET_ALL}")
        try:
            task_id_str = input(f"{Fore.YELLOW}Enter task ID to delete: {Style.RESET_ALL}")
            task_id = int(task_id_str)
            
            if self._task_service.delete_task(task_id):
                print(f"{Fore.GREEN}Task with ID {task_id} deleted successfully.{Style.RESET_ALL}")
            else:
                self._display_error(f"Task with ID {task_id} not found.")
        except ValueError:
            self._display_error("Invalid input. Please enter a valid task ID (a number).")
        except Exception as e:
            self._display_error(f"An unexpected error occurred: {e}")

    def _display_error(self, message: str):
        """
        Displays an error message to the user.
        """
        print(f"\n{Style.BRIGHT}{Fore.RED}ERROR: {message}{Style.RESET_ALL}")
