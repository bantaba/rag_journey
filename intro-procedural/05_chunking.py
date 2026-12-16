"""
This script demonstrates various methods for loading and chunking text from a PDF file
using LangChain components. It compares manual extraction, PyPDFLoader usage, and
applying a RecursiveCharacterTextSplitter to the resulting documents.
"""

import os
from pathlib import Path
from typing import List

from pypdf import PdfReader as pdreader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# --- Configuration ---
PDF_PATH = "./data/test_data.pdf"

# Initialize splitter
# Fixed typo: 'chunkunk_overlap' -> 'chunk_overlap'
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    length_function=len
)

# --- Step 1: Manual Extraction & Splitting ---

print("Step 1: Manual Extraction & Splitting")

page_num: List[str] = []
pages_content: List[str] = []
pdf_meta: List[dict] = []
manual_documents: List[Document] = []

full_text = ""

if os.path.exists(PDF_PATH):
    with open(PDF_PATH, 'rb') as file:
        reader = pdreader(file)
        meta = reader.metadata if reader.metadata else {}

        for i, page in enumerate(reader.pages, start=1):
            content = page.extract_text()
            if content:
                page_num.append(str(i))
                pages_content.append(content)
                full_text += content

                # Extract individual metadata for each page
                page_metadata = {
                    "Author": meta.get("/Author"),
                    "Source": Path(PDF_PATH).name,
                    "Page": i,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
                }
                pdf_meta.append(page_metadata)

                # Manually create Document objects for the list
                manual_documents.append(Document(page_content=content, metadata=page_metadata))

    # Split the aggregated text
    split_text_chunks = text_splitter.split_text(full_text)
    print(f"Manual split (full text) created {len(split_text_chunks)} chunks.")

    # Split the list of individual Document objects (preserves metadata)
    split_manual_docs = text_splitter.split_documents(manual_documents)
    print(f"Manual split (documents) created {len(split_manual_docs)} chunks.")

    print('!*' * 20)
    print(f"Type of split_manual_docs: {type(split_manual_docs)}")
    if split_manual_docs:
        print(f"Sample manual chunk:\n{split_manual_docs[0]}")

    print('!*' * 20)
else:
    print(f"Warning: PDF file not found at {PDF_PATH}")


# --- Step 2: Recommended Approach (PyPDFLoader) ---

print("\nStep 2: Recommended Approach (PyPDFLoader)")

if os.path.exists(PDF_PATH):
    # Directly using PyPDFLoader (recommended)
    loader = PyPDFLoader(PDF_PATH)
    loaded_documents = loader.load()

    print('!*' * 20)
    print(f"Type of loaded_documents: {type(loaded_documents)}")
    if loaded_documents:
        print(f"Sample loaded document:\n{loaded_documents[0]}")
    print('!*' * 20)

    # Split documents (Preserves Metadata)
    split_recommended_docs = text_splitter.split_documents(loaded_documents)
    print(f"Recommended split created {len(split_recommended_docs)} chunks.")
else:
    print("Warning: PDF file not found for PyPDFLoader.")

print("\nChunking procedures completed.")
