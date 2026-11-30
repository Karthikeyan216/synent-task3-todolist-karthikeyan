"""Synent Technologies Internship - Task 3: To-Do List (CLI)"""

def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n--- Your Tasks ---")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def main():
    tasks = []

    print("=" * 35)
    print("          TO-DO LIST")
    print("=" * 35)

    while True:
        print("\nMenu:")
        print("1. Add task")
        print("2. Delete task")
        print("3. View tasks")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            task = input("Enter the task: ").strip()
            if task:
                tasks.append(task)
                print("Task added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if not tasks:
                print("There are no tasks to delete.")
                continue

            view_tasks(tasks)
            try:
                task_number = int(input("Enter the task number to delete: "))
                if 1 <= task_number <= len(tasks):
                    removed_task = tasks.pop(task_number - 1)
                    print(f"Deleted task: {removed_task}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "3":
            view_tasks(tasks)

        elif choice == "4":
            print("Thank you for using the To-Do List. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
