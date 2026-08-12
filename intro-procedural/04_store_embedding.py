import chromadb
import os
import json
from pathlib import Path
from PyPDF2 import PdfReader
from langchain_ollama import OllamaEmbeddings
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('OPENAI_KEY_OLLAMA')
base_url = os.getenv('BASE_URL')

file_path = './data/students.json'
pdf_path = "./data/test_data.pdf"

test_file_path = Path(file_path)
test_pdf_path = Path(pdf_path)
base = Path(r'./staged/rules.md')

model: dict[str, str] = {
    "nomic_text" : "nomic-embed-text",
    "open_ai_ada": "text-embedding-ada-002",
    "all_minilm": "all-minilm"
}

# Create the Chroma DB
client = chromadb.PersistentClient("./Chroma_db")

# Create table in the DB
student_collection = client.get_or_create_collection("Students")
pdf_collection = client.get_or_create_collection("TestPdf")


# Create embedding fcn
ollama_ef = OllamaEmbeddings(model=model["all_minilm"])

if test_file_path.exists():
    # load file as json
    with open(file_path, 'r') as file:
        students = json.load(file)

    # Retrieve content and seperate out into id, document, metadata # content[0].keys()
    student_id, student_document, student_metadata = [], [], []
    for item in students:
        student_id.append(item["id"])
        student_document.append(item["document"])
        student_metadata.append(item["metadata"])
else:
    print('NOT FOUND')


# load pdf
pages: list[str] = []
pdf_meta: list[str] = []
page_num: list[str] = []

if test_pdf_path.exists():
    with open(pdf_path, 'rb') as file:
        meta = PdfReader(file).metadata
        reader = PdfReader(file)
        for item, page in enumerate(reader.pages, start=1):
            page_num.append(str(item))
            pages.append(page.extract_text())
            pdf_meta.append(
                {
                    "Author": meta.get("/Author"),
                    "Source": Path(pdf_path).name,
                    "Page": item,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
                }
            )
else:
    print('NOT FOUND')

# vectorize data
students_embedding = ollama_ef.embed_documents(student_document)
pdf_embedding = ollama_ef.embed_documents(pages)

# Add items to respective collection
student_collection.add(
    ids= student_id,
    documents= student_document,
    metadatas= student_metadata,
    embeddings=students_embedding
)

pdf_collection.add(
    ids= page_num,
    documents=pages,
    metadatas=pdf_meta,
    embeddings=pdf_embedding
)


# Retrieve Embedding with filters and 

pdf_query = pdf_collection.get(
    ids=["4", "13", "27", "54"],
    include=["metadatas", "documents", "embeddings"],
    limit=3
)

print(pdf_query)
print(f'\n\n Keys: {pdf_query.keys()}')

print(f'\n\n Get Specific Students: \n ')
print(student_collection.get(ids=["3","5"]))

# Querying

query = "who studies Science"
student_query = student_collection.query(
    query_texts=[query],
    n_results=2,
    where= { "major": "Sport Science"}
)
print('\n\n ----')
print(student_query["documents"])