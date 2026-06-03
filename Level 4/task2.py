students = [
    {"name": "Alice", "marks": [85, 90, 78]},
    {"name": "Bob",   "marks": [60, 55, 70]},
    {"name": "Carol", "marks": [95, 88, 92]},
    {"name": "David", "marks": [40, 50, 45]}
]

def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"

def generate_reports():
    print("Student Report Card")
    print("-" * 40)

    for student in students:
        name    = student["name"]
        marks   = student["marks"]
        total   = sum(marks)
        average = total / len(marks)
        grade   = get_grade(average)

        print(f"Name    : {name}")
        print(f"Marks   : {marks}")
        print(f"Total   : {total}")
        print(f"Average : {average:.2f}")
        print(f"Grade   : {grade}")
        print("-" * 40)

generate_reports()