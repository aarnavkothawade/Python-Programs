def read_file(filename):
    file = open(filename, "r")
    lines = file.readlines()
    file.close()

    if len(lines) == 0:
        print("File is empty.")
    else:
        print(f"Contents of '{filename}':")
        print("-" * 30)
        for i, line in enumerate(lines, 1):
            print(f"Line {i}: {line.strip()}")

read_file("records.txt")