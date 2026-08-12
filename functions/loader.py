"""
Utility module for abstracting complex file loading from various formats.

This module contains helper functions to read data from local files (PDF, JSON, etc.) 
and standardize the output format into a list of LangChain Document objects 
or structured dictionaries for consistency.
"""

import json
from pypdf import PdfReader
from pathlib import Path
from typing import Tuple, Dict, Any, List

# TODO : Out -> list[dict] or list[Document]
# def load_text(file_path: Path) -> List[Document]:
#     pass


def load_pdf(file_path: str) -> str:
    results = ''
    try:        
        with open(file_path, 'rb') as file:
            reader = PdfReader(file)
            for item in reader.pages:
                results += item.extract_text()
    except FileNotFoundError:
        print(f"ERROR: PDF failed. File not found at {file_path}")
    except Exception as e:
        print(f"ERROR: An unexpected error occurred with PyPDF2: {e}")
    return results

def extract_text_and_metadata(file_path: Path) -> Dict[str, Any]:
    """
    Extracts text and metadata from PDF
    """
    results = {"metadata": None, "pages": []}

    try:
        with open(file_path, 'rb') as pdf:
            reader = PdfReader(pdf)
            results["metadata"] = reader.metadata if reader.metadata else {}
            
            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                results["pages"].append({
                    "page_num": i,
                    "text": text,
                })
    except FileNotFoundError:
        print(f'ERROR: File not found at {file_path}')
    except Exception as e:
        print(f"ERROR: An unexpected error occurred with PDF: {e}")
    return results


# def load_custom_file(file_path: str) -> list[Document]:
    """
    Placeholder function to simulate loading content from a custom file format.

    Args:
        file_path: The absolute or relative path to the custom data file.

    Returns:
        A list of langchain Document objects containing the parsed text and metadata.

    Raises:
        FileNotFoundError: If the provided file_path does not exist.

    Example:
        >>> docs = load_custom_file("./data/my_custom_report.dat")
        >>> print(len(docs))
    """
    # Implementation details will be added later
    raise NotImplementedError("The function to load custom files is a placeholder.")
