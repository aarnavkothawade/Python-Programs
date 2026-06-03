print("Enter 9 numbers for the 3x3 grid (row by row):")
grid = []
for i in range(3):
    while True:
        row_input = input(f"Enter 3 numbers for Row {i+1} (separated by spaces): ").split()
        if len(row_input) == 3:
            grid.append([int(x) for x in row_input])
            break
        else:
            print("Please enter exactly 3 numbers.")

all_numbers = [num for row in grid for num in row]

print("\nYour Grid:")
for row in grid:
    print(row)

if len(all_numbers) == len(set(all_numbers)):
    print("\nAll numbers in the grid are unique!")
else:
    seen = set()
    duplicates = set()
    for num in all_numbers:
        if num in seen:
            duplicates.add(num)
        seen.add(num)
    print(f"\nDuplicate numbers found: {duplicates}")