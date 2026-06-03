import datetime

def write_log(message):
    now       = datetime.datetime.now()
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
    entry     = "[" + timestamp + "] " + message + "\n"

    file = open("log.txt", "a")
    file.write(entry)
    file.close()
    print(f"Log saved: {entry.strip()}")

def view_logs():
    file = open("log.txt", "r")
    logs = file.readlines()
    file.close()

    print("\nLog File Entries:")
    print("-" * 40)
    for log in logs:
        print(log.strip())

write_log("System started")
write_log("Record added for Alice")
write_log("Record added for Bob")
write_log("System stopped")

view_logs()