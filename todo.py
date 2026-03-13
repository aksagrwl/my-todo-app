todos = []

def show_menu():
    print("\n--- To-Do List ---")
    print("1. View all tasks")
    print("2. Add a task")
    print("3. Delete a task")
    print("4. Quit")

def view_tasks():
    if len(todos) == 0:
        print("No tasks yet!")
    else:
        print("\nYour tasks:")
        for i, task in enumerate(todos, 1):
            print(f"  {i}. {task}")

def add_task():
    task = input("Enter a new task: ")
    todos.append(task)
    print(f"Added: {task}")

def delete_task():
    view_tasks()
    if len(todos) > 0:
        num = int(input("Enter task number to delete: "))
        removed = todos.pop(num - 1)
        print(f"Deleted: {removed}")

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option, try again.")
