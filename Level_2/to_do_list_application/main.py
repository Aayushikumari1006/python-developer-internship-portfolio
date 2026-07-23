import json
import os
from datetime import datetime

# ==============================
# CONFIGURATION
# ==============================

TASKS_FILE = "tasks.json"

# ==============================
# FILE HANDLING
# ==============================

def load_tasks():
    """
    Load tasks from JSON file.
    Creates the file automatically if it doesn't exist.
    """

    if not os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "w") as file:
            json.dump([], file, indent=4)

    try:
        with open(TASKS_FILE, "r") as file:
            tasks = json.load(file)
            tasks.sort(key=lambda task: task["id"])
            return tasks

    except json.JSONDecodeError:
        print("\n[ERROR] tasks.json is corrupted.")
        print("Creating a fresh task database...\n")

        with open(TASKS_FILE, "w") as file:
            json.dump([], file, indent=4)

        return []


def save_tasks(tasks):
    """Save tasks into JSON file."""

    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# ==============================
# HELPER FUNCTIONS
# ==============================

def generate_task_id(tasks):
    """Generate the next task ID."""

    if not tasks:
        return 1

    return max(task["id"] for task in tasks) + 1


def get_current_time():
    """Return current timestamp."""

    return datetime.now().strftime("%d-%m-%Y %H:%M")


def print_separator():
    print("-" * 70)


def print_heading(title):
    print_separator()
    print(title.center(70))
    print_separator()


# ==============================
# DISPLAY FUNCTIONS
# ==============================

def display_task(task):
    """Display one task neatly."""

    status = "✔ Completed" if task["completed"] else "⏳ Pending"

    print(f"""
ID          : {task['id']}
Title       : {task['title']}
Priority    : {task['priority']}
Due Date    : {task['due_date']}
Status      : {status}
Created At  : {task['created_at']}
Completed At: {task['completed_at']}
""")


def view_tasks(tasks):
    """Display all tasks."""

    print_heading("ALL TASKS")

    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        display_task(task)
        print_separator()


# ==============================
# ADD TASK
# ==============================

def add_task(tasks):
    """Add a new task."""

    print_heading("ADD NEW TASK")

    title = " ".join(input("Task Title : ").split())

    if not title:
        print("Task title cannot be empty.")
        return

    print("\nPriority Options")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    priority_choice = input("Choose Priority (1-3): ").strip()

    priority_map = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    priority = priority_map.get(priority_choice, "Medium")

    while True:
        due_date = input(
        "Due Date (DD-MM-YYYY) [Press Enter to skip]: "
    ).strip()

        if due_date == "":
            due_date = "Not Set"
            break

        try:
            datetime.strptime(due_date, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY.")

    new_task = {
        "id": generate_task_id(tasks),
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "completed": False,
        "created_at": get_current_time(),
        "completed_at": "-"
    }

    tasks.append(new_task)
    save_tasks(tasks)

    print(
    f"\nTask #{new_task['id']} added successfully!"
)

# ==============================
# EDIT TASK
# ==============================

def edit_task(tasks):
    """Edit an existing task."""

    print_heading("EDIT TASK")

    if not tasks:
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter Task ID to edit: "))
    except ValueError:
        print("Invalid Task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:

            print(f"\nCurrent Title      : {task['title']}")

            new_title = " ".join(
                input("New Title (Press Enter to keep same): ").split()
            )

            if new_title:
                task["title"] = new_title

            print("\nPriority Options")
            print("1. High")
            print("2. Medium")
            print("3. Low")

            priority_choice = input(
                "New Priority (Press Enter to keep same): "
            ).strip()

            priority_map = {
                "1": "High",
                "2": "Medium",
                "3": "Low"
            }

            if priority_choice in priority_map:
                task["priority"] = priority_map[priority_choice]

            while True:
                new_due = input(
                    "New Due Date (DD-MM-YYYY) (Press Enter to keep same): "
                ).strip()

                if new_due == "":
                    break

                try:
                    datetime.strptime(new_due, "%d-%m-%Y")
                    task["due_date"] = new_due
                    break

                except ValueError:
                    print("Invalid date. Please use DD-MM-YYYY.")

            save_tasks(tasks)

            print("\nTask updated successfully!")
            return

    print("Task ID not found.")

# ==============================
# DELETE TASK
# ==============================

def delete_task(tasks):
    """Delete a task."""

    print_heading("DELETE TASK")

    if not tasks:
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("Invalid Task ID.")
        return

    for task in tasks:
        if task["id"] == task_id:

            confirm = input(
            f"Delete '{task['title']}'? (y/n): ").strip().lower()

            if confirm == "y":
                tasks.remove(task)
                save_tasks(tasks)
                print("Task deleted successfully.")
            else:
                print("Deletion cancelled.")

            return

    print("Task ID not found.")


# ==============================
# MARK TASK AS COMPLETED
# ==============================

def mark_completed(tasks):
    """Mark task as completed."""

    print_heading("MARK TASK AS COMPLETED")

    if not tasks:
        print("No tasks available.")
        return

    try:
        task_id = int(input("Enter Task ID: "))
    except ValueError:
        print("Invalid Task ID.")
        return

    for task in tasks:

        if task["id"] == task_id:

            if task["completed"]:
                print("Task is already completed.")
                return

            task["completed"] = True
            task["completed_at"] = get_current_time()

            save_tasks(tasks)

            print("Task marked as completed.")
            return

    print("Task ID not found.")


# ==============================
# SEARCH TASK
# ==============================

def search_tasks(tasks):
    """Search tasks by title."""

    print_heading("SEARCH TASK")

    if not tasks:
        print("No tasks available.")
        return

    keyword = " ".join(
    input("Enter keyword: ").split()
    ).lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    found = False

    for task in tasks:

        if keyword in task["title"].lower():
            display_task(task)
            print_separator()
            found = True

    if not found:
        print("No matching tasks found.")


# ==============================
# FILTER TASKS
# ==============================

def filter_tasks(tasks):
    """View pending or completed tasks."""

    print_heading("FILTER TASKS")

    print("1. Pending Tasks")
    print("2. Completed Tasks")

    choice = input("\nChoose option: ").strip()

    if choice == "1":
        filtered = [
            task for task in tasks
            if not task["completed"]
        ]
        heading = "PENDING TASKS"

    elif choice == "2":
        filtered = [
            task for task in tasks
            if task["completed"]
        ]
        heading = "COMPLETED TASKS"

    else:
        print("Invalid option.")
        return

    print_heading(heading)

    if not filtered:
        print("No tasks found.")
        return

    for task in filtered:
        display_task(task)
        print_separator()

# ==============================
# STATISTICS DASHBOARD
# ==============================

def show_statistics(tasks):
    """Display task statistics."""

    print_heading("TASK STATISTICS")

    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed

    high = sum(task["priority"] == "High" for task in tasks)
    medium = sum(task["priority"] == "Medium" for task in tasks)
    low = sum(task["priority"] == "Low" for task in tasks)

    print(f"Total Tasks      : {total}")
    print(f"Completed Tasks  : {completed}")
    print(f"Pending Tasks    : {pending}")
    completion_rate = (
    (completed / total) * 100
    if total > 0 else 0
)

    print(f"Completion Rate  : {completion_rate:.1f}%")
    print_separator()
    print("Priority Distribution")
    print(f"High   : {high}")
    print(f"Medium : {medium}")
    print(f"Low    : {low}")


# ==============================
# SORT TASKS
# ==============================

def sort_tasks(tasks):
    """Display tasks sorted by priority."""

    print_heading("TASKS SORTED BY PRIORITY")

    if not tasks:
        print("No tasks available.")
        return

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda task: priority_order.get(task["priority"], 4)
    )

    for task in sorted_tasks:
        display_task(task)
        print_separator()


# ==============================
# MAIN MENU
# ==============================

def print_menu():
    """Display the main menu."""

    print("\n")
    print("=" * 70)
    print("         TO-DO LIST APPLICATION")
    print("=" * 70)

    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Edit Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Search Tasks")
    print("7. Filter Tasks")
    print("8. View Statistics")
    print("9. Sort Tasks by Priority")
    print("0. Exit")

    print("=" * 70)


# ==============================
# MENU CONTROLLER
# ==============================

def handle_choice(choice, tasks):
    """Execute menu options."""

    if choice == "1":
        add_task(tasks)

    elif choice == "2":
        view_tasks(tasks)

    elif choice == "3":
        edit_task(tasks)

    elif choice == "4":
        delete_task(tasks)

    elif choice == "5":
        mark_completed(tasks)

    elif choice == "6":
        search_tasks(tasks)

    elif choice == "7":
        filter_tasks(tasks)

    elif choice == "8":
        show_statistics(tasks)

    elif choice == "9":
        sort_tasks(tasks)

    elif choice == "0":
        print("\nThank you for using the To-Do List Application.")
        print("Have a productive day!")
        return False

    else:
        print("\nInvalid choice. Please select a valid option.")

    return True

# ==============================
# MAIN FUNCTION
# ==============================

def main():
    """Main program loop."""

    tasks = load_tasks()

    while True:
        print_menu()

        choice = input("Enter your choice: ").strip()

        continue_program = handle_choice(choice, tasks)

        if not continue_program:
            break

        input("\nPress Enter to continue...")


# ==============================
# PROGRAM ENTRY POINT
# ==============================

if __name__ == "__main__":
    main()