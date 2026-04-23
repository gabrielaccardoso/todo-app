def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")

def load_tasks():
    try:
        with open("tasks.txt", "r") as f:
            return f.read().splitlines()
    except:
        return []

tasks = load_tasks()

while True:
    print("\n1. Add task\n2. View tasks\n3. Remove task\n4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        if task:
            tasks.append(task)
            save_tasks()

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("No tasks to remove.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            try:
                num = int(input("Task number to remove: "))
                if 1 <= num <= len(tasks):
                    tasks.pop(num - 1)
                    save_tasks()
                else:
                    print("Invalid task number")
            except ValueError:
                print("Invalid input")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
