"""
Module for storing and retrieving embeddings for student data and PDF documents.

This script performs a procedural sequence of tasks:
1. Setup the ChromaDB environment and embedding models.
2. Load and vectorize student data from JSON.
3. Load and vectorize PDF data.
4. Verify storage and retrieval through sample queries.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Tuple

import chromadb
from dotenv import load_dotenv
from langchain_ollama import OllamaEmbeddings
from PyPDF2 import PdfReader

# --- Configuration ---
load_dotenv()

# Paths
FILE_PATH = Path('./data/students.json')
PDF_PATH = Path('./data/test_data.pdf')
CHROMA_DB_DIR = './Chroma_db'

# Model Configuration
MODEL_CONFIG: Dict[str, str] = {
    'nomic_text': 'nomic-embed-text',
    'open_ai_ada': 'text-embedding-ada-002',
    'all_minilm': 'all-minilm'
}

# --- Step 1: Initialize Database and Embedding Model ---

# Initialize the ChromaDB persistent client
client = chromadb.PersistentClient(CHROMA_DB_DIR)

# Create or retrieve collections
student_collection = client.get_or_create_collection('Students')
pdf_collection = client.get_or_create_collection('TestPdf')

# Initialize the embedding model
embedding_model = OllamaEmbeddings(model=MODEL_CONFIG['all_minilm'])

print("Step 1: Initialization complete.")


# --- Step 2: Process Student Data ---

print("\nStep 2: Processing student data...")

if FILE_PATH.exists():
    with open(FILE_PATH, 'r') as file:
        students = json.load(file)

    student_ids = []
    student_documents = []
    student_metadatas = []

    for item in students:
        student_ids.append(item['id'])
        student_documents.append(item['document'])
        student_metadatas.append(item['metadata'])

    # Generate embeddings
    student_embeddings = embedding_model.embed_documents(student_documents)

    # Store in ChromaDB
    student_collection.add(
        ids=student_ids,
        documents=student_documents,
        metadatas=student_metadatas,
        embeddings=student_embeddings
    )
    print(f"Successfully stored {len(student_ids)} student records.")
else:
    print(f"Warning: Student file not found at {FILE_PATH}")


# --- Step 3: Process PDF Data ---

print("\nStep 3: Processing PDF data...")

if PDF_PATH.exists():
    with open(PDF_PATH, 'rb') as file:
        reader = PdfReader(file)
        meta = reader.metadata

        page_numbers = []
        pages_content = []
        pdf_metadatas = []

        for i, page in enumerate(reader.pages, start=1):
            page_numbers.append(str(i))
            pages_content.append(page.extract_text())
            pdf_metadatas.append({
                'Author': meta.get('/Author'),
                'Source': PDF_PATH.name,
                'Page': i,
                'Creator': meta.get('/Creator'),
                'Producer': meta.get('/Producer')
            })

    # Generate embeddings
    pdf_embeddings = embedding_model.embed_documents(pages_content)

    # Store in ChromaDB
    pdf_collection.add(
        ids=page_numbers,
        documents=pages_content,
        metadatas=pdf_metadatas,
        embeddings=pdf_embeddings
    )
    print(f"Successfully stored {len(page_numbers)} PDF pages.")
else:
    print(f"Warning: PDF file not found at {PDF_PATH}")


# --- Step 4: Verification ---

print("\nStep 4: Verifying data retrieval...")

# Verify PDF collection retrieval
pdf_query = pdf_collection.get(
    ids=['4', '13', '27', '54'],
    include=['metadatas', 'documents', 'embeddings'],
    limit=3
)
print(f"PDF Query Result: {pdf_query}")
print(f"Keys in PDF Query: {pdf_query.keys()}")

# Verify specific student records
print(f"\nGet Specific Students (IDs 3, 5):")
print(student_collection.get(ids=['3', '5']))

# Verify filtered search
print("\nQuerying with filters:")
query_text = 'who studies Science'
# Using 'Sport Science' to match original script's filtering logic
student_query = student_collection.query(
    query_texts=[query_text],
    n_results=2,
    where={'major': 'Sport Science'}
)
print(f"Query Results Documents: {student_query['documents']}")

print("\nProcedural flow completed successfully.")
