import os
import shutil

def organize_files(folder):
    categories = {
        "Images"    : ["jpg", "jpeg", "png", "gif"],
        "Documents" : ["pdf", "docx", "txt", "xlsx"],
        "Videos"    : ["mp4", "mov", "avi"],
        "Audio"     : ["mp3", "wav"],
        "Others"    : []
    }

    for filename in os.listdir(folder):
        if os.path.isdir(os.path.join(folder, filename)):
            continue

        extension = filename.split(".")[-1].lower()
        moved     = False

        for category, extensions in categories.items():
            if extension in extensions:
                destination = os.path.join(folder, category)

                if not os.path.exists(destination):
                    os.makedirs(destination)

                shutil.move(os.path.join(folder, filename), os.path.join(destination, filename))
                print(f"Moved '{filename}' → {category}")
                moved = True
                break

        if not moved:
            destination = os.path.join(folder, "Others")
            if not os.path.exists(destination):
                os.makedirs(destination)
            shutil.move(os.path.join(folder, filename), os.path.join(destination, filename))
            print(f"Moved '{filename}' → Others")

# Run organizer
organize_files("my_folder")