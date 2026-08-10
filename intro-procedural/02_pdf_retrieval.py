from pypdf import PdfReader
import pdfplumber as pdfreader

pdf_path = "./data/azure_architecture.pdf"
pdf_path2 = "./data/test_data.pdf"

# Using pypdf
reader1 = PdfReader(pdf_path)
meta = reader1.metadata
print(f'\n Reader1 Type: {reader1}')
print(f'\n Total # of Pages: {len(reader1.pages)}')
print(f'\n\n Metadata: \n {meta}')

# Iterate through doc
for page_number, page in enumerate(reader1.pages, start=1):
    print(f'Page #: {page_number}')
    print(type(page))
    print(f'\n\n Print Text\n {page.extract_text()}')


# Using pdfplumber
with pdfreader.open(pdf_path2) as pdf:
    pages = []
    metadata = pdf.metadata
    for page in pdf.pages:
        pages.append(page.extract_text())

print(f'\n\n # of Pages: {len(pages)}')
print(metadata.keys())    
print(metadata.get("Author"))      