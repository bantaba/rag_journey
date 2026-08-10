'''
# This script demonstrates various methods for loading and chunking text from a PDF file 
# using LangChain components. It compares manual extraction, PyPDFLoader usage, and applying 
# a RecursiveCharacterTextSplitter to the resulting documents.
'''

from PyPDF2 import PdfReader
from pypdf import PdfReader as pdreader
from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# Initialize splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunkunk_overlap=50,
    length_function=len
)

pdf_path = "./data/test_data.pdf"
text = ''
pages: list[str] = []
pdf_meta: list[str] = []
page_num: list[str] = []
pdf_doc = []

# Loose other metadata
# with open(pdf_path, 'rb') as file:
#     reader = PdfReader(file)
#     for item in reader.pages:
#         text += item.extract_text()

with open(pdf_path, 'rb') as file:
    reader = pdreader(file)
    meta = reader.metadata if reader.metadata else {}
    for item, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            # Individually extract PDF into respective list item
            page_num.append(str(item))
            pages.append(text)
            pdf_meta.append({
                    "Author": meta.get("/Author"),
                    "Source": Path(pdf_path).name,
                    "Page": item,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
            })
            # Manually Extract item into a doc
            pdf_doc.append(Document({
                    "Author": meta.get("/Author"),
                    "Source": Path(pdf_path).name,
                    "Page": item,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
            }, text))
# Create a document from list objects
pdf_docs = Document(pages, pdf_meta)
text_docs = text_splitter.split_text(text)

# Pass list of Document  obj to splitter
split_pdf_doc = text_splitter.split_documents(pdf_doc)
print('!*' * 20)
print(type(split_pdf_doc))

# -----
# Directly using PDF with PyPDFLoader (recommended)
loader = PyPDFLoader(pdf_path)
documents = loader.load()

print('!*' * 20)
print(type(documents))
print('!*' * 20)
print(documents[0])

# Split documents (Preserves Metadata)
split_docs = text_splitter.split_documents(documents)

