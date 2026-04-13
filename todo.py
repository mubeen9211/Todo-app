import json

FILE = "tasks.json"

def load_tasks():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def show_tasks(tasks):
    if not tasks:
        print("No tasks found!")
        return
    for i, task in enumerate(tasks):
        status = "✔" if task["done"] else "❌"
        print(f"{i+1}. {task['title']} [{status}]")

def add_task(tasks):
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    print("Task added!")

def delete_task(tasks):
    show_tasks(tasks)
    i = int(input("Enter task number to delete: ")) - 1
    if 0 <= i < len(tasks):
        tasks.pop(i)
        print("Task deleted!")

def mark_done(tasks):
    show_tasks(tasks)
    i = int(input("Enter task number done: ")) - 1
    if 0 <= i < len(tasks):
        tasks[i]["done"] = True
        print("Marked as done!")

def menu():
    tasks = load_tasks()

    while True:
        print("\n--- TO DO APP ---")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Done")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Saved! Bye 👋")
            break
        else:
            print("Invalid choice!")

menu()