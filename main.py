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


def main():
    """Run the menu until the user chooses Exit."""
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using WorkTrack. Goodbye!")
            break
        elif choice in ("1", "2", "3", "4", "5", "6", "7"):
            print("We will connect this option to its feature in the next coding steps.")
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
