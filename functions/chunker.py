"""
    Module for handling text chunking and PDF document processing.
    This module contains utility functions responsible for:
        - Splitting raw text into manageable chunks (`chunk_text`).
        - Processing structured data from multiple pages within a PDF structure, 
            applying metadata merging, and chunking the resulting documents (`chunk_pdf`).
        
"""

from pypdf import PdfReader 
from pathlib import Path
from typing import Tuple, Dict, Any, List
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader



text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=300,
        length_function=len
)


def chunk_text(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError(f"text must be a string, but {type(data)} was passed")
    else:
        chunk = text_splitter.split_text(text)
        print(f'Text is split into * {str(len(chunk))} * chunks)')
        return chunk

def split_text(document: Dict[str, Any] ) -> list[Dict[str, Any]]:
    if not isinstance(document, dict):
        raise TypeError(f"Expect a Dict, but provided a {type(document)}")

    #  Extract base components
    meta: Dict[str, Any] = document.get("metadata", {})
    page_list: List[Dict[str, Any]] = document.get("pages", [])

    document_to_chunk: List[Dict[str, Any]] = []

    #  Iterate through individual pages
    for item in page_list:
        # Extract page text
        page_text: str = item.get("text", "")

        # Extract page-specific metadata safely
        item_meta: Dict[str, Any] = item.get("metadata", {})

        # Merge global metadata with page-specific metadata using dictionary unpacking
        local_meta: Dict[str, Any] = {**meta, **item_meta}

         # Construct the final chunk dictionary and append it to the list
        document_to_chunk.append({
            "text": page_text,
            "metadata": local_meta
        })

    print(f"Successfully created {len(document_to_chunk)} initial documents.")

    # Extract raw texts and metadatas into separate flat lists
    texts = [doc["text"] for doc in document_to_chunk]
    metadatas = [doc["metadata"] for doc in document_to_chunk]

    # Use create_documents() on the list of correctly formed documents
    # automatically splits text and converts it into framework Document objects
    split_doc = text_splitter.create_documents(document_to_chunk)

    # Use split_documents() on the list of correctly formed documents
    split_doc = text_splitter.split_documents(document_to_chunk)
    print(f'Document is successfully split into * {str(len(split_doc))} * chunks)')

    return split_doc

def chunk_pdf(data: Dict[str, Any]) -> list[Document]:
    """Chunks the pages contained in structured data."""
    
    if not isinstance(text, str):
            raise TypeError(f"Expect a Dict, but provided a {type(data)}")

    # The metadata from data["metadata"] is global to all pages.
    global_metadata = data.get("metadata", {}) 
    page_list = data.get("pages", [])

    document_to_chunk: List[Document] = []
    for page in page_list:
        text = page.get("text")
        # Page-specific metadata should merge with global metadata
        local_metadata = {**global_metadata, **page.get("metadata", {})} 
        
        if text and local_metadata:
            # Create a Document object for the current page
            doc = Document(page_content=text, metadata=local_metadata)
            document_to_chunk.append(doc)

    print(f"Successfully created {len(document_to_chunk)} initial documents.")

    # Use split_documents() on the list of correctly formed documents
    split_doc = text_splitter.split_documents(document_to_chunk)
    print(f'Document is successfully split into * {str(len(split_doc))} * chunks)')

    return split_doc

