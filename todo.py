tasks = []

try:
    with open("tasks.txt", "r") as file:
        tasks = [line.strip() for line in file]
except FileNotFoundError:
    tasks = []

while True:
    print("\n===== TO DO LIST =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Enter a new task: ")
        tasks.append(task)

        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(task + "\n")

        print("Task added successfully!")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks available to remove.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            remove_task = input("Enter task to remove: ")

            if remove_task in tasks:
                tasks.remove(remove_task)

                with open("tasks.txt", "w") as file:
                    for task in tasks:
                        file.write(task + "\n")

                print("Task removed successfully!")
            else:
                print("Task not found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")