import chromadb
import os
from pypdf import PdfReader
from pathlib import Path
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Load and extract pdf
def extract_text(file_path):
    text = ''
    try:
        with open(file_path, 'rb') as file:
            reader = PdfReader(file)
            metadata = reader.metadata

            for page in reader.pages:
                text += page.extract_text()

        return text
    except Exception as e:
        pass

def split_text(text, chunk_size=500, chunk_overlap=50):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        length_function = len
    )

    chunks = text_splitter.split_text(text)
    print(f'Text split into {str(len(chunks))} chunks')
    return chunks


def generate_embeddings(chunks):
    embeddings = OllamaEmbeddings(model='all-minilm')
    return [embeddings.embed_query(chunk) for chunk in chunks]


def store_in_chroma(chunks, embeddings):
    persist_directory = os.path.abspath('chroma_db')
    print(f'Using directory path: {persist_directory}')

    client = chromadb.PersistentClient(path=persist_directory)
    ollama_ef = OllamaEmbeddings(model='all-minilm')

    collection = client.get_or_create_collection(
        name="pdf_embedding",
        # embedding_function= ollama_ef
    )

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        print(f'Storing: {i}')
        collection.add(
            ids= [f"chunk_{i}"],
            embeddings= [embedding],
            documents=[chunk]
        )

    print(f'Total items in collection: {collection.count(i)}')    

def test_path(file_path):
    
    if not Path(file_path).exists:
        print(f'Path provided {file_path} not found')
        raise FileNotFoundError
    return file_path

def check_data():
    # Check contents in Dir
    persist_directory = os.path.abspath('chroma_db')
    for root, dirs, files in os.walk(persist_directory):
        level = root.replace(persist_directory, '').count(os.sep)
        indent = ' ' * 4 * (level)
        print(f'{indent}{os.path.basename(root)}/')
        subindent = ' ' * 4 * (level + 1)
        for f in files:
            print(f'{subindent}{f}')


# Main fcn
if __name__ == "__main__":
    pdf_path = "./data/space_cadets.pdf"
    
    
    def process_pdf(pdf_path: str):
        path_obj = Path(pdf_path)

        if not Path(pdf_path).exists():
            print(f"Error: Path '{path_obj.resolve()}' does not exist.")
            print(f"Current Directory: {Path.cwd()}")
            raise FileNotFoundError(f'The provided file {pdf_path} was not found')
            

        if not path_obj.is_file():
            raise IsADirectoryError(f'The path {pdf_path} is a directory, not a file.')

        text = extract_text(pdf_path)
        print(text[:55])
        print(f'\nextract_text() returned type: {type(text)}')

        text_chunks = split_text(text)
        print(text_chunks[0])
        print(f'\nsplit_text() return type: {type(text_chunks)}')

        generated_embed = generate_embeddings(text_chunks)
        # print(generated_embed[0])

        store_in_chroma(text_chunks, generated_embed)

    # check_data()

    

    process_pdf(pdf_path)
   