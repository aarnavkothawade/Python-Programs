def analyze_numbers(filename):
    file    = open(filename, "r")
    lines   = file.readlines()
    file.close()

    numbers = []
    for line in lines:
        if line.strip() != "":
            numbers.append(int(line.strip()))

    total   = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)

    print("Numerical Data Report")
    print("-" * 30)
    print(f"  Numbers : {numbers}")
    print(f"  Total   : {total}")
    print(f"  Average : {average:.2f}")
    print(f"  Maximum : {maximum}")
    print(f"  Minimum : {minimum}")

analyze_numbers("numbers.txt")