import os
import shutil
import datetime

def backup_folder(source_folder):
    if not os.path.exists(source_folder):
        print("Source folder does not exist.")
        return

    now             = datetime.datetime.now()
    timestamp       = now.strftime("%Y-%m-%d_%H-%M-%S")
    backup_name     = "backup_" + timestamp
    destination     = os.path.join("backups", backup_name)

    if not os.path.exists("backups"):
        os.makedirs("backups")

    shutil.copytree(source_folder, destination)

    print("Backup completed successfully.")
    print("Source      : " + source_folder)
    print("Saved To    : " + destination)
    print("Timestamp   : " + timestamp)

    count = 0
    for filename in os.listdir(destination):
        count += 1
    print("Total Files : " + str(count))

# Run backup
backup_folder("my_folder")