import csv
import os
from datetime import datetime

TASKS_FILE = os.path.join(os.path.dirname(__file__), "DATA", "tasks.csv")
FIELD_NAMES = ["task_id", "title", "description", "category", "priority", "due_date", "status", "completion_date"]


def show_menu():
    """Display the available WorkTrack options."""
    print()
    print("===== WorkTrack: Employee Productivity Manager =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Search tasks")
    print("4. Update a task")
    print("5. Mark a task completed")
    print("6. Delete a task")
    print("7. View productivity summary and charts")
    print("8. Exit")


def view_tasks():
    """Read and display tasks saved in the CSV file."""
    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            tasks = list(reader)

        if len(tasks) == 0:
            print("There are no tasks to show yet.")
            return

        print()
        print("--- All Tasks ---")
        for task in tasks:
            print()
            print("ID:", task["task_id"], "-", task["title"])
            print("Category:", task["category"], "| Priority:", task["priority"])
            print("Due date:", task["due_date"], "| Status:", task["status"])

    except FileNotFoundError:
        print("Task file not found. Please check that DATA/tasks.csv exists.")


def add_task():
    """Ask for task details and save the new task in the CSV file."""
    print()
    print("--- Add a Task ---")

    title = input("Task title: ").strip()
    while title == "":
        print("The title cannot be empty.")
        title = input("Task title: ").strip()

    description = input("Short description (optional): ").strip()

    categories = ["Projects", "Meetings", "Administration", "Customer Support", "Other"]
    print("Choose a category:")
    for number, category in enumerate(categories, start=1):
        print(str(number) + ".", category)

    category_choice = input("Enter a number (1-5): ").strip()
    while category_choice not in ("1", "2", "3", "4", "5"):
        print("Please choose a number from 1 to 5.")
        category_choice = input("Enter a number (1-5): ").strip()
    category = categories[int(category_choice) - 1]

    priorities = ["High", "Medium", "Low"]
    print("Choose a priority:")
    for number, priority in enumerate(priorities, start=1):
        print(str(number) + ".", priority)

    priority_choice = input("Enter a number (1-3): ").strip()
    while priority_choice not in ("1", "2", "3"):
        print("Please choose a number from 1 to 3.")
        priority_choice = input("Enter a number (1-3): ").strip()
    priority = priorities[int(priority_choice) - 1]

    due_date = input("Due date (DD-MM-YYYY): ").strip()
    while True:
        try:
            datetime.strptime(due_date, "%d-%m-%Y")
            break
        except ValueError:
            print("Please enter a real date in DD-MM-YYYY format, for example 25-12-2026.")
            due_date = input("Due date (DD-MM-YYYY): ").strip()

    tasks = []
    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            tasks = list(csv.DictReader(file))
    except FileNotFoundError:
        tasks = []

    next_id = 1
    for task in tasks:
        try:
            task_id = int(task["task_id"])
            if task_id >= next_id:
                next_id = task_id + 1
        except (ValueError, KeyError):
            continue

    new_task = {
        "task_id": str(next_id),
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": "Pending",
        "completion_date": ""
    }
    tasks.append(new_task)

    try:
        with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(tasks)
        print("Task added successfully. Your task ID is", next_id)
    except OSError:
        print("Could not save the task. Check that the DATA folder is available.")


def main():
    """Run the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using WorkTrack. Goodbye!")
            break
        elif choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice in ("3", "4", "5", "6", "7"):
            print("We will connect this option to its feature in the next coding steps.")
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
