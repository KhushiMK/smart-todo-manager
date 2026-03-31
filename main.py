# Smart To-Do Manager
# CLI-based application using Python and JSON for storage

# Features:
# - Add, delete, update tasks
# - Mark tasks as completed
# - JSON-based storage
# - CLI interface

# Import required libraries
import json , os

# ================== STORAGE FUNCTIONS ==================
# Load tasks from JSON file
def load_tasks():
    try:    
        with open("tasks.json","r")as file:
            return json.load(file)
    except:
        return []

# Save tasks to JSON file
def save_tasks(task):
    with open("tasks.json","w")as file:
        json.dump(task,file, indent = 4)

# ================== TASK OPERATIONS ==================

# Add a new task
def add_task(tasks):
    title = input("Enter task: ")
    priority = input("Enter priority (low/medium/high): ")

    new_task = {
        "id": len(tasks) + 1,
        "task": title,
        "priority": priority,
        "status": False
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added successfully!")


# View all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for task in tasks:
        if task["status"] == True:
            print(f"{task['id']}. {task['task']} | Priority: {task['priority']} | Status: Completed")
        else:
            print(f"{task['id']}. {task['task']} | Priority: {task['priority']} | Status: Pending")


# Delete a task by ID
def delete_task(tasks):
    task_id = int(input("Enter task ID to delete: "))

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task not found.")


# Mark task as completed
def mark_completed(tasks):
    task_id = int(input("Enter task ID to mark as completed: "))

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task not found.")


# Filter tasks
def filter_tasks(tasks):
    print("1. Completed Tasks")
    print("2. Pending Tasks")

    choice = input("Choose filter option: ")

    if choice == "1":
        filtered = [t for t in tasks if t["status"]]
    elif choice == "2":
        filtered = [t for t in tasks if not t["status"]]
    else:
        print("Invalid choice")
        return

    if not filtered:
        print("No tasks found.")
        return

    for task in filtered:
        status = "✔ Completed" if task["status"] else "✘ Pending"
        print(f"{task['id']}. {task['task']} | Priority: {task['priority']} | {status}")
# ================== MAIN LOOP ==================

tasks = load_tasks()

while True:
    print("\n--- Smart To-Do Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. Filter Tasks")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        view_tasks(tasks)
    elif choice == "3":
        delete_task(tasks)
    elif choice == "4":
        mark_completed(tasks)
    elif choice == "5":
        filter_tasks(tasks)
    elif choice == "6":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")