import csv
import os

TASKS_FILE = os.path.join(os.path.dirname(__file__), "DATA", "tasks.csv")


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


def main():
    """Run the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using WorkTrack. Goodbye!")
            break
        elif choice == "2":
            view_tasks()
        elif choice in ("1", "3", "4", "5", "6", "7"):
            print("We will connect this option to its feature in the next coding steps.")
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
