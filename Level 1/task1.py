grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("3x3 Number Grid:\n")

for row in grid:
    print("|", " | ".join(str(num) for num in row), "|")