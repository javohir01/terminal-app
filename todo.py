tasks = []

def show_menu():
    print("\n--- Simple Task Tracker ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Vazifani bajarilgan deb belgilash")
    print("4. Remove Task")
    print("5. Exit")
    print("Please choose an option (1-4):")

def add_task():
    task = input("Enter the task to add: ")
    if task:
        tasks.append({"text": task, "done": False})
        print(f"✅ Task '{task}' added.")
    else:
        print("❌ Task cannot be empty.")  

def view_tasks():
    if not tasks:
        print("❌ Tasks list is empty.")
        return
    
    print("\n📋 Tasks:")

    if tasks and len(tasks) > 0:
        print("Current Tasks:")
        for i, task in enumerate(tasks):
            status = "✅" if task["done"] else "❌"
            print(f"{i+1}. {status} {task['text']}")
    else:
        print("No tasks available.")    

def mark_done():
    view_tasks()
    index = int(input("Which task was done? Input task number: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print("👍 Task done.")
    else:
        print("⚠️ Invalid number.")

def remove_task():    
    view_tasks()
    index = int(input("Which task do you want to delete ? Input task number: ")) - 1
    if 0 <= index < len(tasks):
        task = tasks.pop(index)
        print(f"✅ Task '{task['text']}' deletet from tasks list.") 
    else:
        print("⚠️ Invalid number.")

while True:
    show_menu()
    choice = input("Enter your choice: ")   
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()        
    elif choice == '3':
        mark_done()
    elif choice == '4':
        remove_task()
    elif choice == '4':
        print("Exiting the Todo List. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
