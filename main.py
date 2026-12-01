import json
import os
from datetime import datetime

TASK_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(title):
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "status": "Pending",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"[+] Task added: {title}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found in the workflow.")
        return
    print("\n--- Current Workflow Tasks ---")
    for t in tasks:
        print(f"{t['id']}. {t['title']} [{t['status']}] - ({t['created_at']})")
    print("------------------------------\n")

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["status"] = "Completed"
            save_tasks(tasks)
            print(f"[✓] Task {task_id} marked as completed!")
            return
    print(f"[!] Task ID {task_id} not found.")

def main():
    print("=========================================")
    print("   Welcome to My-Awesome-Tool v1.0.0     ")
    print("=========================================")
    while True:
        print("\nOptions: 1. Add Task | 2. View Tasks | 3. Complete Task | 4. Exit")
        choice = input("Select an option (1-4): ").strip()
        
        if choice == "1":
            title = input("Enter task description: ").strip()
            if title:
                add_task(title)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            try:
                tid = int(input("Enter Task ID to complete: "))
                complete_task(tid)
            except ValueError:
                print("[!] Please enter a valid number.")
        elif choice == "4":
            print("Exiting My-Awesome-Tool. Goodbye!")
            break
        else:
            print("[!] Invalid choice. Try again.")

if __name__ == "__main__":
    main()
    
