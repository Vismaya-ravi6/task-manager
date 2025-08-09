#Project 2: To-Do List Manager 
# Author: Vismaya G R
# Description:
# Simple Task Tracker CLI App
# Manage tasks: add, view, delete, mark done/undone
# Tasks saved in "my_tasks.txt" file

import os
FILE_NAME = "my_tasks.txt"
def load_task_list():
    tasks = []
    if os.path.isfile(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    if "|" in line:
                        task_text, status = line.split("|", 1)
                        tasks.append([task_text.strip(), status.strip()])
                    else:
                        tasks.append([line, "0"])
    return tasks
def save_task_list(tasks):
    with open(FILE_NAME, "w") as file:
        for task, done in tasks:
            file.write(f"{task} | {done}\n")
def show_tasks(tasks):
    if not tasks:
        print("\nYour task list is empty.\n")
    else:
        print("\nTasks:")
        for idx, (task, done) in enumerate(tasks, 1):
            status = "Done" if done == "1" else "Not Done"
            print(f"  {idx}. [{status}] {task}")
        print()
def add_new_task(tasks):
    task_desc = input("Enter new task: ").strip()
    if task_desc:
        tasks.append([task_desc, "0"])
        save_task_list(tasks)
        print(f"Task added: {task_desc}\n")
    else:
        print("Task description cannot be empty.\n")
def delete_task(tasks):
    if not tasks:
        print("\nNo tasks to delete.\n")
        return
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            save_task_list(tasks)
            print(f"Deleted task: {removed[0]}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")
def toggle_task_done(tasks):
    if not tasks:
        print("\nNo tasks to update.\n")
        return
    show_tasks(tasks)
    try:
        choice = int(input("Enter task number to toggle done status: "))
        if 1 <= choice <= len(tasks):
            current = tasks[choice - 1][1]
            tasks[choice - 1][1] = "0" if current == "1" else "1"
            save_task_list(tasks)
            status = "Done" if tasks[choice - 1][1] == "1" else "Not Done"
            print(f"Task '{tasks[choice - 1][0]}' marked as {status}.\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")
def main():
    print("Welcome to your Task Tracker!\n")
    tasks = load_task_list()
    while True:
        print("Select an option:")
        print("1. View tasks")
        print("2. Add task")
        print("3. Delete task")
        print("4. Mark task done/undone")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_new_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            toggle_task_done(tasks)
        elif choice == "5":
            print("\nGoodbye! Tasks saved.")
            break
        else:
            print("Invalid choice, please enter 1-5.\n")
if __name__ == "__main__":
    main()
