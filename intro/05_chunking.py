from PyPDF2 import PdfReader
from pypdf import PdfReader as pdreader
from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# Initialize splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap= 50,
    length_function= len
)

pdf_path = "./data/test_data.pdf"
text = ''
pages: list[str] = []
pdf_meta: list[str] = []
page_num: list[str] = []
pdf_doc = []

# Loose other metadata
with open(pdf_path, 'rb') as file:
    reader = PdfReader(file)
    for item in reader.pages:
        text += item.extract_text()

with open(pdf_path, 'rb') as file:
    reader = pdreader(file)
    meta = pdreader(file).metadata
    for item, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            # Individually extract PDF into respective list item
            page_num.append(str(item))
            pages.append(text)
            pdf_meta.append(
                {
                    "Author": meta.get("/Author"),
                    "Source": Path(pdf_path).name,
                    "Page": item,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
                }
            )

            # Manually Extract item into a doc

            pdf_doc.append(Document(
                page_content= text,
                metadata= {
                    "Author": meta.get("/Author"),
                    "Source": Path(pdf_path).name,
                    "Page": item,
                    "Creator": meta.get("/Creator"),
                    "Producer": meta.get("/Producer")
                }
            ))

# Create a document from list objects
# pdf_docs = Document(
#      page_content= text, # pages, is a list and page_content type iexpects s a str
#      metadata= pdf_meta   # Type mismatch, need to fix for proper type
# )

text_docs = text_splitter.split_text(text)

# # for doc in text_docs:
# #     print(doc)
# #     print("*-" * 20)

# # Pass list of Document  obj to splitter
split_pdf_doc = text_splitter.split_documents(pdf_doc)
#TODO: Fix Error
# split_pdf_docs = text_splitter.split_documents(pdf_docs)
print('!*' * 20)
print(type(split_pdf_doc))
# print(split_pdf_doc)


# %%%%%%%%%%%%%%%
# ============
# -- Directly using PDF with PyPDFLoader (recommended)
# Load the PDF to create a list of Document Objects
loader = PyPDFLoader(pdf_path)
documents = loader.load()

print('!*' * 20)
print(type(documents))
print('!*' * 20)
print(documents[0])

# Split documents (Preserves Metadata)
split_docs = text_splitter.split_documents(documents)

# # Results; split docs is a list of Document objects with source metadata, similar to earlier ver
# print('!*' * 20)
# print(f"\n\nNumber of chunks: {len(split_docs)}")
# print('!*' * 20)
# print(f"\n\nFirst chunk metadata: {split_docs[0].metadata}")
