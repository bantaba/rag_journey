import json
from pathlib import Path
from PyPDF2 import PdfReader
from langchain_ollama import OllamaEmbeddings

# --- Configuration ---
JSON_FILE_PATH = './data/students.json'
PDF_FILE_PATH = './data/test_data.pdf'

# Model Configuration
MODELS = {
    'nomic_text': 'nomic-embed-text',
    'open_ai_ada': 'text-embedding-ada-002',
    'all_minilm': 'all-minilm'
}

# --- Initialization ---
# Initialize the embedding model
embedding_model = OllamaEmbeddings(model=MODELS['all_minilm'])

# --- 1. Process JSON Data ---
# Load JSON and extract document text for embedding
with open(JSON_FILE_PATH, 'r', encoding='utf-8') as file:
    json_content = json.load(file)

# We extract the 'document' field from each student record
json_documents = [student['document'] for student in json_content]
print(f'Extracted {len(json_documents)} documents from JSON.')

# --- 2. Process PDF Data ---
# Load PDF and extract text from every page
pdf_pages = []
with open(PDF_FILE_PATH, 'rb') as pdf_file:
    reader = PdfReader(pdf_file)
    meta = reader.metadata

    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            pdf_pages.append(text)

print(f'Extracted {len(pdf_pages)} pages from PDF.')
print(f'PDF Metadata: {meta}')

# --- 3. Generate Embeddings ---
# Combine all text data into a single list for embedding
all_documents = json_documents + pdf_pages

print(f'Generating embeddings for {len(all_documents)} total documents...')
all_embeddings = embedding_model.embed_documents(all_documents)

# --- 4. Display Results ---
# Print the results and the dimensions of the resulting vectors
print('\\n' + '='*40)
print('EMBEDDING RESULTS')
print('='*40)
print(f'Total Documents: {len(all_documents)}')
if all_embeddings:
    print(f'Vector Dimension: {len(all_embeddings[0])}')
    print(f'Sample Embedding (first 5 dims): {all_embeddings[0][:5]}')
print('='*40)

# Note: This script follows a procedural pattern.
# In the next step (04_store_embedding.py), we will transition
# towards storing these embeddings in a vector database.
