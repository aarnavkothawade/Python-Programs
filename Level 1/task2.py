grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

number = int(input("Enter a number to search in the grid: "))

found = False
for i, row in enumerate(grid):
    for j, val in enumerate(row):
        if val == number:
            print(f"Number {number} found at Row {i+1}, Column {j+1}")
            found = True
            break

if not found:
    print(f"Number {number} does not exist in the grid.")