tasks = []


def add_task():
    task = input("Enter the task: ").strip()

    if task:
        tasks.append({"task": task, "completed": False})
        print("✅ Task added successfully!")
    else:
        print("❌ Task cannot be empty.")


def view_tasks():
    if not tasks:
        print("\n📋 No tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for i, item in enumerate(tasks, start=1):
        status = "✓ Completed" if item["completed"] else "○ Pending"
        print(f"{i}. {item['task']} - {status}")

    print("================================")


def mark_completed():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to mark as completed: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("✅ Task marked as completed!")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to update: "))

        if 1 <= number <= len(tasks):
            new_task = input("Enter the new task: ").strip()

            if new_task:
                tasks[number - 1]["task"] = new_task
                print("✅ Task updated successfully!")
            else:
                print("❌ Task cannot be empty.")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            deleted = tasks.pop(number - 1)
            print(f"🗑️ '{deleted['task']}' deleted successfully!")
        else:
            print("❌ Invalid task number.")

    except ValueError:
        print("❌ Please enter a valid number.")


def main():
    while True:
        print("\n========== TO-DO LIST ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            mark_completed()

        elif choice == "4":
            update_task()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            print("Thank you for using the To-Do List! 👋")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()