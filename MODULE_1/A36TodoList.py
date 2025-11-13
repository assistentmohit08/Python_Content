# It’s a simple Command Line Interface (CLI) app where you can:
# Add new tasks
# View all tasks
# Mark tasks as done
# Delete tasks


# 2️⃣ Why we use it?
# 👉 A To-Do List app helps you organize your work — it’s the most common project to learn:
# Lists & file handling
# Loops, functions, conditionals
# CRUD operations (Create, Read, Update, Delete)



# start 
tasks = []

def show_menu():
    print("\nTo-Do List Menu:")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks():
    if not tasks:
        print("No task found.")
    else:
        print("\nYour tasks : ")
        for i , task in enumerate(tasks , start=1):
            status = "✓"  if task['done']else "✗"
            print(f"{i}. [{status}] {task['title']}")

def add_task():
    title = input("Enter task title :")
    tasks.append({'title':title , "done":False})
    print(f"Task '{title}' added.")

def delete_task():
    view_tasks()
    try:
        index = int(input("Enter task number to delete: ")) - 1
        removed_task = tasks.pop(index)
        print(f"Task '{removed_task['title']}' deleted.")
    except (IndexError , ValueError):
        print("Invalid task number.")

def mark_done():
    view_tasks()
    try:
        index = int(input("Enter task number to mark as done: ")) - 1
        tasks[index]['done'] = True
        print(f"Task '{tasks[index]['title']}' marked as done.")
        
    except (IndexError , ValueError):
        print("Invalid task number.")


# Main program loop
while True:
    show_menu()
    choose = input("Choose an option (1-5): ")
    if choose == '1':
        view_tasks()
    elif choose == '2':
        add_task()
    elif choose == '3':
        mark_done()
    elif choose == '4':
        delete_task()
    elif choose == '5':
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option.")
# End of To-Do List app code