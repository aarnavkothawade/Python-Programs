def save_record(name, age, city):
    file = open("records.txt", "a")
    file.write(name + "," + age + "," + city + "\n")
    file.close()
    print(f"Record saved for {name}")

def retrieve_records():
    file = open("records.txt", "r")
    lines = file.readlines()
    file.close()

    print("\nRetrieved Records:")
    print("-" * 30)
    for i, line in enumerate(lines, 1):
        parts = line.strip().split(",")
        print(f"{i}. Name: {parts[0]} | Age: {parts[1]} | City: {parts[2]}")

save_record("Alice", "25", "Mumbai")
save_record("Bob",   "30", "Delhi")
save_record("Carol", "22", "Pune")

retrieve_records()