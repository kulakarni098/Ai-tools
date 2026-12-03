tasks = []

def add_task():
    task = input("Enter a task: ")
    if task.strip():
        tasks.append({"task": task, "done": False})
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")

def view_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["done"] else "Pending"
            print(f"{i}. {task['task']} - {status}")

def complete_task():
    view_tasks()
    if tasks:
        try:
            number = int(input("Enter task number to complete: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["done"] = True
                print("Task completed!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
        