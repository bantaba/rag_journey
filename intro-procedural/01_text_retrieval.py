import json

# Configuration
FILE_PATH = './data/students.json'

# 1. Load the data
# We open the file once and parse it directly into a list of dictionaries.
with open(FILE_PATH, 'r', encoding='utf-8') as file:
    students = json.load(file)

print(f"Successfully loaded {len(students)} records from {FILE_PATH}")

# 2. Inspect the structure
if students:
    print(f"Keys in first record: {list(students[0].keys())}")
else:
    print("Warning: The JSON file appeared to be empty.")

# 3. Extract data into respective lists
# We use list comprehensions here. This remains procedural (top-down execution)
# but is much cleaner than manual .append() loops.
student_ids = [student["id"] for student in students]
student_documents = [student["document"] for student in students]
student_metadata = [student["metadata"] for student in students]

# 4. Display the results
print("\n--- Extracted Data ---")
print(f"IDs: {student_ids}")
print(f"Documents (first 2): {student_documents[:2]}")
print(f"Metadata: {student_metadata}")