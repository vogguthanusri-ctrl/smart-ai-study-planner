print("Welcome to AI Study Planner")
tasks = []
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")
    elif choice == "2":
        print("Your Tasks:")
        for t in tasks:
            print("-", t)
    elif choice == "3":
        break
    else:
        print("Invalid choice")
