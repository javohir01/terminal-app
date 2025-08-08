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
        print("❌ Hech qanday vazifa yo‘q.")
        return
    
    print("\n📋 Vazifalar:")

    if tasks and len(tasks) > 0:
        print("Current Tasks:")
        for i, task in enumerate(tasks):
            status = "✅" if task["done"] else "❌"
            print(f"{i+1}. {status} {task['text']}")
    else:
        print("No tasks available.")    

def mark_done():
    view_tasks()
    index = int(input("Qaysi vazifa bajarildi? Raqamini kiriting: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        print("👍 Vazifa bajarildi deb belgilandi.")
    else:
        print("⚠️ Noto‘g‘ri raqam.")

def remove_task():    
    view_tasks()
    index = int(input("Qaysi vazifani o‘chirishni xohlaysiz? Raqamini kiriting: ")) - 1
    if 0 <= index < len(tasks):
        task = tasks.pop(index)
        print(f"✅ Vazifa '{task['text']}' ro‘yxatdan o‘chirildi.") 
    else:
        print("⚠️ Noto‘g‘ri raqam.")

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
