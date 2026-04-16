tasks = []
def add_task():
    task = input("Enter task: ")
    priority = input("Enter priority (High/Medium/Low): ")
    tasks.append((task, priority))
    print("Task added!")
def view_tasks():
    print("\nYour Tasks:")
    for t, p in tasks:
        print(f"{t} - {p}")
def suggest_study_time():
    print("\nAI Suggestion:")
    print("Focus on high priority tasks first and study in 25 min intervals.")
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. AI Suggestion")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        suggest_study_time()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
