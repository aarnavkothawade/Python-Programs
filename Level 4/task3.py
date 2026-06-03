def add_task(task):
    file = open("tasks.txt", "a", encoding="utf-8")
    file.write("[ ] " + task + "\n")
    file.close()
    print(f"Task added: {task}")

def view_tasks():
    try:
        file  = open("tasks.txt", "r", encoding="utf-8")
        tasks = file.readlines()
        file.close()

        if len(tasks) == 0:
            print("No tasks found.")
        else:
            print("\nYour Task List:")
            print("-" * 30)
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task.strip()}")

    except FileNotFoundError:
        print("No task file found. Please add a task first.")

def complete_task(task_number):
    try:
        file  = open("tasks.txt", "r", encoding="utf-8")
        tasks = file.readlines()
        file.close()

        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number.")
            return

        updated_line = tasks[task_number - 1].replace("[ ]", "[DONE]")
        tasks[task_number - 1] = updated_line

        file = open("tasks.txt", "w", encoding="utf-8")
        for task in tasks:
            file.write(task)
        file.close()

        print(f"Task {task_number} marked as complete!")

    except FileNotFoundError:
        print("No task file found. Please add a task first.")

add_task("Buy groceries")
add_task("Complete Python assignment")
add_task("Read a book")

# View tasks
view_tasks()

# Complete a task
complete_task(2)

# View updated list
view_tasks()