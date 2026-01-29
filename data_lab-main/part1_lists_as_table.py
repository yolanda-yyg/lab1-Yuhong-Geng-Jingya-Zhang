"""Part 1: Lists as Tables
Each row is a list: [id, name, school, credits]
Schema is implicit — your code depends on correct indexes.
"""

students = [
    [1, "Alice", "GSAS", 32],
    [2, "Bob", "Tandon", 28],
    [3, "Carol", "GSAS", 40],
    [4, "Dan", "CAS", 18]
]
# columns: [id, name, school, credits]

# TODO 1: Print all student names (one per line)
for row in students:
    print(row[1])

# TODO 2: Print only the students in GSAS (id and name)
for row in students:
    if row[2] == "GSAS":
        print(row[0], row[1])

# TODO 3: Print students with credits > 30 (name and credits)
for row in students:
    if row[3] > 30:
        print(row[1], row[3])
# TODO 4: Insert a new student row for: id=5, name='Eve', school='CAS', credits=22
students.append([5, "Eve", "CAS", 22])

# TODO 5: Update Bob’s credits to 30
for row in students:
    if row[1] == "Bob":
        row[3] = 30

# Reflection (answer in a comment):
# TODO: What breaks if we insert a new column at position 2?
#row[2] would no longer be "school" and row[3] would not be "credits",so filters would read or modify the wrong columns.