"""Part 3: Tuples as Records
A tuple is immutable. In databases, 'tuple' can also mean a row/record.
"""

students = [
    (1, "Alice", "GSAS", 32),
    (2, "Bob", "Tandon", 28),
    (3, "Carol", "GSAS", 40)
]
# columns: (id, name, school, credits)

# TODO 1: Print the name for each record
for record in students:
    print(record[1])

# TODO 2: Try to change Bob’s credits directly (observe the error)
try:
    for record in students:
        if record[1] == "Bob":
            record[3] = 30  
except TypeError as e:
    print("Error:", e)
# TODO 3: Create a new tuple for Bob with credits=30 and replace the old record in the list
new_students = []
for record in students:
    if record[1] == "Bob":
        new_record = (record[0], record[1], record[2], 30)
        new_students.append(new_record)
    else:
        new_students.append(record)
students = new_students
# Reflection (answer in a comment):
# TODO: Why might immutability be good for data integrity?
#makes updates more explicit and easier 