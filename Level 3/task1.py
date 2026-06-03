records = []

def add_record(name, age, city):
    record = {"name": name, "age": age, "city": city}
    records.append(record)
    print(f"Record added for {name}")

def view_records():
    if len(records) == 0:
        print("No records found.")
    else:
        print("\n All Records:")
        print("-" * 30)
        for i, record in enumerate(records, 1):
            print(f"{i}. Name: {record['name']} | Age: {record['age']} | City: {record['city']}")

add_record("Alice", 25, "Mumbai")
add_record("Bob",   30, "Delhi")
add_record("Carol", 22, "Pune")

view_records()