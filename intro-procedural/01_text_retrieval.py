import json

file_path = './data/students.json'


# Using this will import as str
with open(file_path, 'r') as file:
    content = file.read()

# Opening with json, keeps
with open(file_path, 'r', encoding='utf-8') as file:
    students = json.load(file)

print(content)
print(f'Content Type: {type(content)}')

print(content)
print(f'\n\nStudents Type: {type(students)}')

print(f'\n List the Keys ONLY\n {students[0].keys()}\n\n')

# List Comprehension
# print( [student["id"] for student in students])
# print( [student["document"] for student in students])
# print( [student["metadata"] for student in students])

# manipulate the file content into respective
student_id, student_document, student_metadata = [], [], []
for item in students:
    student_id.append(item["id"])
    student_document.append(item["document"])
    student_metadata.append(item["metadata"])

print(student_id)
print(student_document)
print(student_metadata)
# for key, values in enumerate(students):
#     print(f'\n\nKey: {key}')    


''' # ---> Func
    laod_pdf
        Inputs:
            file path: str
        Output:
            returns str
    extract_text_and_metadata
            Inputs:
                text: str
            Output:
                returns list
        
'''