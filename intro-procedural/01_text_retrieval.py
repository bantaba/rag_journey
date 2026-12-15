import json

# --- Configuration ---
FILE_PATH = 'data/students.json'

# --- Data Loading ---
# Open the file once and parse the JSON content.
# This is the first step in the procedural flow.
with open(FILE_PATH, 'r', encoding='utf-8') as file:
    students = json.load(file)

print(f'Successfully loaded {len(students)} records from {FILE_PATH}')

# --- Data Inspection ---
# Quickly verify the keys of the first record for debugging/validation.
if students:
    print(f'Keys available in record: {list(students[0].keys())}')
else:
    print('Warning: The data source is empty.')

# --- Data Extraction ---
# We use list comprehensions to extract specific fields into their own lists.
# This maintains a linear top-to-bottom flow while keeping the code concise.
student_ids = [s['id'] for s in students]
student_documents = [s['document'] for s in students]
student_metadata = [s['metadata'] for s in students]

# --- Results Output ---
# Display the extracted lists to the console.
print('\n' + '='*30)
print('EXTRACTED DATA SUMMARY')
print('='*30)
print(f'IDs: {student_ids}')
print(f'Documents (first 2): {student_documents[:2]}')
print(f'Metadata: {student_metadata}')
print('='*30)

# Note: This script follows a procedural pattern. 
# In the next procedural step, we will handle PDF data retrieval.
