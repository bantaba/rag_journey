import json
from pathlib import Path
from PyPDF2 import PdfReader
from langchain_ollama import OllamaEmbeddings


file_path = './data/students.json'
pdf_path = "./data/azure_architecture.pdf"
pdf_path2 = "./data/test_data.pdf"

model: dict[str, str] = {
    "nomic_text" : "nomic-embed-text",
    "open_ai_ada": "text-embedding-ada-002",
    "all_minilm": "all-minilm"
}

# Create embedding fcn
ollama_ef = OllamaEmbeddings(model=model["all_minilm"])

# Load the files
with open(file_path, 'r') as file:
    content = json.load(file)

data = content[0].keys()
print(f'\n\n Print Keys: {list(data)}\n\n')

# Extract id, document, metadata key in the content
students_doc = [student["document"] for student in content]
student_metadata = [student["metadata"] for student in content]
student_id = [student["id"] for student in content]
print(f'\n Students Type: {type(students_doc)}\n')

# PDF File
with open(pdf_path2, 'rb') as pdf:
    reader = PdfReader(pdf)
    meta = reader.metadata
    pages = []
    for page_num, page in enumerate(reader.pages):
        pages.append(page.extract_text())
        # print(f'Page #: {page_num}')
        # print(page.extract_text())

    #     pages.append(
    #         {
    #             "text": page.extract_text(),
    #             "metadata": {
    #                 "source": Path(pdf_path2).name,
    #                 "page": page_num
    #                 "Author": meta.get("Author")
    #             }
    #         }
    #     )

# Embed entire doc/file
# print(f'File Type: {type(students_doc)}')
# print(f'PDF type: {type(pages)}')
# file_vector = ollama_ef.embed_documents(students_doc)  
# pdf_vector = ollama_ef.embed_documents(pages)

# # Print Embedding types
# print(f'Student File Type: {type(file_vector)}')
# print(f'PDF Vector Type: {type(pdf_vector)}')
# print(f'Vector Dimension Length: Students = {len(file_vector[0])}; PDF = {len(pdf_vector[0])}')

print(meta)