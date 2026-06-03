import csv

def read_csv(filename):
    file   = open(filename, "r", encoding="utf-8")
    reader = csv.reader(file)
    rows   = list(reader)
    file.close()

    if len(rows) == 0:
        print("File is empty.")
        return

    header = rows[0]
    data   = rows[1:]

    # Calculate column width for clean display
    col_width = 15

    # Print header
    header_line = ""
    for col in header:
        header_line += col.ljust(col_width)
    print(header_line)
    print("-" * (col_width * len(header)))

    # Print each row
    for row in data:
        row_line = ""
        for col in row:
            row_line += col.ljust(col_width)
        print(row_line)

read_csv("students.csv")