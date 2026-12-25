tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    print("\n--- YOUR TASKS ---")
    if not tasks:
        print("No tasks available!")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def show_menu():
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task - Option B")
    print("4. Complete Task")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Feature not implemented yet!")