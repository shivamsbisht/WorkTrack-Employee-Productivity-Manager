import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt


TASKS_FILE = os.path.join(os.path.dirname(__file__), "DATA", "tasks.csv")
FIELD_NAMES = ["task_id", "title", "description", "category", "priority", "due_date", "status", "completion_date"]
CHARTS_FOLDER = os.path.join(os.path.dirname(__file__), "evidence", "charts")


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

def search_tasks():
    """Search for tasks by ID, title, or category."""
    search_text = input("Enter a task ID, title, or category: ").strip().lower()

    if search_text == "":
        print("Please enter something to search for.")
        return

    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            tasks = list(csv.DictReader(file))

        found_tasks = []

        for task in tasks:
            if (
                search_text in task["task_id"].lower()
                or search_text in task["title"].lower()
                or search_text in task["category"].lower()
            ):
                found_tasks.append(task)

        if len(found_tasks) == 0:
            print("No matching tasks were found.")
        else:
            print()
            print("--- Search Results ---")
            for task in found_tasks:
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

def update_task():
    """Update a task's title, description, or due date."""
    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            tasks = list(csv.DictReader(file))
    except FileNotFoundError:
        print("Task file not found. Please check that DATA/tasks.csv exists.")
        return

    if len(tasks) == 0:
        print("There are no tasks to update.")
        return

    task_id = input("Enter the ID of the task to update: ").strip()
    selected_task = None

    for task in tasks:
        if task["task_id"] == task_id:
            selected_task = task
            break

    if selected_task is None:
        print("No task with that ID was found.")
        return

    print("Current title:", selected_task["title"])
    new_title = input("New title (press Enter to keep current): ").strip()
    if new_title != "":
        selected_task["title"] = new_title

    print("Current description:", selected_task["description"])
    new_description = input("New description (press Enter to keep current): ").strip()
    if new_description != "":
        selected_task["description"] = new_description

    print("Current due date:", selected_task["due_date"])
    new_due_date = input("New due date (DD-MM-YYYY, or Enter to keep current): ").strip()

    if new_due_date != "":
        while True:
            try:
                datetime.strptime(new_due_date, "%d-%m-%Y")
                selected_task["due_date"] = new_due_date
                break
            except ValueError:
                print("Please enter a real date in DD-MM-YYYY format.")
                new_due_date = input("New due date (DD-MM-YYYY): ").strip()

    try:
        with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(tasks)
        print("Task updated successfully.")
    except OSError:
        print("Could not save the update. Check that the DATA folder is available.")

def complete_task():
    """Mark a task as completed and record the completion date."""
    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            tasks = list(csv.DictReader(file))
    except FileNotFoundError:
        print("Task file not found. Please check that DATA/tasks.csv exists.")
        return

    if len(tasks) == 0:
        print("There are no tasks to update.")
        return

    task_id = input("Enter the ID of the task to mark completed: ").strip()
    selected_task = None

    for task in tasks:
        if task["task_id"] == task_id:
            selected_task = task
            break

    if selected_task is None:
        print("No task with that ID was found.")
        return

    if selected_task["status"] == "Completed":
        print("This task is already completed.")
        return

    selected_task["status"] = "Completed"
    selected_task["completion_date"] = datetime.now().strftime("%d-%m-%Y")

    try:
        with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(tasks)
        print("Task marked as completed.")
    except OSError:
        print("Could not save the update. Check that the DATA folder is available.")

def delete_task():
    """Delete a task after asking the user to confirm."""
    try:
        with open(TASKS_FILE, "r", newline="", encoding="utf-8") as file:
            tasks = list(csv.DictReader(file))
    except FileNotFoundError:
        print("Task file not found. Please check that DATA/tasks.csv exists.")
        return

    task_id = input("Enter the ID of the task to delete: ").strip()
    task_to_delete = None

    for task in tasks:
        if task["task_id"] == task_id:
            task_to_delete = task
            break

    if task_to_delete is None:
        print("No task with that ID was found.")
        return

    print("Task:", task_to_delete["title"])
    confirm = input("Are you sure you want to delete it? (y/n): ").strip().lower()

    if confirm != "y":
        print("Deletion cancelled.")
        return

    tasks.remove(task_to_delete)

    try:
        with open(TASKS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(tasks)
        print("Task deleted successfully.")
    except OSError:
        print("Could not save the change. Check that the DATA folder is available.")

def productivity_summary():
    """Show task statistics and save productivity charts."""
    try:
        data = pd.read_csv(TASKS_FILE)
    except FileNotFoundError:
        print("Task file not found. Please check that DATA/tasks.csv exists.")
        return
    except pd.errors.EmptyDataError:
        print("The task file is empty.")
        return

    if data.empty:
        print("There are no tasks to analyze yet.")
        return

    if "status" not in data.columns or "category" not in data.columns:
        print("The task file is missing the status or category column.")
        return

    data["status"] = data["status"].fillna("Unknown").astype(str).str.strip()
    data["category"] = data["category"].fillna("Other").astype(str).str.strip()

    total_tasks = len(data)
    completed_tasks = (data["status"].str.lower() == "completed").sum()
    pending_tasks = (data["status"].str.lower() == "pending").sum()
    completion_rate = completed_tasks / total_tasks * 100

    print()
    print("--- Productivity Summary ---")
    print("Total tasks:", total_tasks)
    print("Completed tasks:", completed_tasks)
    print("Pending tasks:", pending_tasks)
    print("Completion rate:", round(completion_rate, 1), "%")

    category_counts = data["category"].value_counts()
    busiest_category = category_counts.idxmax()
    print("Category with the most tasks:", busiest_category)

    try:
        os.makedirs(CHARTS_FOLDER, exist_ok=True)

        status_counts = data["status"].value_counts()
        status_counts.plot(
            kind="pie",
            autopct="%1.1f%%",
            startangle=90
        )
        plt.title("Task Status")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(os.path.join(CHARTS_FOLDER, "task_status_pie.png"))
        plt.close()

        category_counts.plot(kind="bar", color="steelblue")
        plt.title("Tasks by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Tasks")
        plt.xticks(rotation=30, ha="right")
        plt.tight_layout()
        plt.savefig(os.path.join(CHARTS_FOLDER, "tasks_by_category.png"))
        plt.close()

        print("Charts saved in the evidence/charts folder.")
    except OSError:
        print("Could not save the charts. Check that the project folder is available.")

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
        elif choice == "3":
            search_tasks()
        elif choice == "4":
            update_task()
        elif choice == "5":
            complete_task()
        elif choice == "6":
            delete_task()
        elif choice == "7":
            productivity_summary()
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
