"""Part 4: Indexing with a Dictionary (id -> row)
This mimics a database index for fast lookups.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 30},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# Build an index: id -> student row
index_by_id = {}
for row in students:
    index_by_id[row["id"]] = row

# TODO 1: Use index_by_id to print the record for id=3
print(index_by_id.get(3))
def find_by_id(index, student_id):
    """Return the row for student_id, or None if missing."""
    # TODO 2: implement
    return index.get(student_id)
# TODO 3: Insert a new student into BOTH students and index_by_id
#   Example: {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
new_student = {"id": 5, "name": "Eve", "school": "CAS", "credits": 22}
students.append(new_student)
index_by_id[new_student["id"]] = new_student

# TODO 4: Update a student’s credits using the index (show list reflects it too)
index_by_id[2]["credits"] = 35
for row in students:
    if row["id"] == 2:
        row["credits"] = 35
# Reflection (answer in a comment):
# TODO: Why is dict lookup conceptually faster than scanning a list?
#Dict lookup is conceptually faster because it uses hashing to jump directly to a key