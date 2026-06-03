import datetime

NOTES_FILE = "notes.txt"
TASKS_FILE = "tasks.txt"
LOG_FILE   = "log.txt"

def write_log(action):
    now       = datetime.datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    file      = open(LOG_FILE, "a", encoding="utf-8")
    file.write("[" + timestamp + "] " + action + "\n")
    file.close()

def add_note(note):
    file = open(NOTES_FILE, "a", encoding="utf-8")
    file.write(note + "\n")
    file.close()
    write_log("Note added: " + note)
    print("Note saved.")

def view_notes():
    try:
        file  = open(NOTES_FILE, "r", encoding="utf-8")
        notes = file.readlines()
        file.close()
        print("\nYour Notes:")
        print("-" * 30)
        for i, note in enumerate(notes, 1):
            print(str(i) + ". " + note.strip())
    except FileNotFoundError:
        print("No notes found.")

def add_task(task):
    file = open(TASKS_FILE, "a", encoding="utf-8")
    file.write("[ ] " + task + "\n")
    file.close()
    write_log("Task added: " + task)
    print("Task saved.")

def view_tasks():
    try:
        file  = open(TASKS_FILE, "r", encoding="utf-8")
        tasks = file.readlines()
        file.close()
        print("\nYour Tasks:")
        print("-" * 30)
        for i, task in enumerate(tasks, 1):
            print(str(i) + ". " + task.strip())
    except FileNotFoundError:
        print("No tasks found.")

def view_log():
    try:
        file = open(LOG_FILE, "r", encoding="utf-8")
        logs = file.readlines()
        file.close()
        print("\nActivity Log:")
        print("-" * 30)
        for log in logs:
            print(log.strip())
    except FileNotFoundError:
        print("No log found.")

# Run the utility tool
add_note("Buy a new keyboard")
add_note("Read Python documentation")
add_task("Finish assignment")
add_task("Call the bank")

view_notes()
view_tasks()
view_log()