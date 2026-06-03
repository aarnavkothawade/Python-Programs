grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Row-wise Sum:\n")

for i, row in enumerate(grid):
    row_sum = sum(row)
    print(f"Row {i+1}: {row} -> Sum = {row_sum}")