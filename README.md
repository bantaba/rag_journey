# Project Name: RAG Journey

This RAG system ingests structured JSON data and unstructured PDFs to build a searchable knowledge base capable of answering complex, context-specific questions using local vector embeddings.

## ✨ Overview

This repository implements a **Retrieval-Augmented Generation (RAG)** system designed to answer complex questions using proprietary and diverse datasets. It ingests data from structured JSON files and unstructured PDF documents, converts them into high-dimensional vector embeddings, stores these vectors in a persistent ChromaDB instance, and allows for semantic search retrieval.

### 🚀 Key Features
*   **Multi-Format Ingestion:** Supports loading and chunking content from both **PDFs** (using `PyPDF2`/`pdfplumber`) and **JSON** files.
*   **Vector Database:** Utilizes **ChromaDB** for scalable, local vector storage.
*   **Embedding Pipeline:** Leverages **Ollama** to generate embeddings using models like `all-minilm`, ensuring context is semantically rich.
*   **Modular Design:** The project separates concerns into distinct stages: Loading $\rightarrow$ Chunking $\rightarrow$ Embedding $\rightarrow$ Storing/Querying.

## 🛠️ Getting Started

Follow these steps to get the development environment up and running.

### Prerequisites
You must have the following software installed and running:
1.  **Python 3.8+**
2.  **Ollama:** The local LLM service must be running in the background, and you must have pulled the required embedding model (e.g., `nomic-text`).

### Installation
1.  **Clone the repository:**
    ```bash
    git clone [repository-url]
    cd [project-name]
    ```
2.  **Install Dependencies:** Install all necessary Python packages listed in `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```
3.  **Set Environment Variables:** Create a `.env` file in the root directory and populate it with any required API keys or base URLs.

### Basic Usage Flow (Conceptual)
The project workflow is linear: **Load $\rightarrow$ Embed $\rightarrow$ Store $\rightarrow$ Query**. You should run the ingestion scripts first to populate the vector store before querying.

1.  **Ingest Data:** Execute the appropriate script from the `intro/` directory to process and embed your sources (e.g., running PDF ingestion).
2.  **Query:** Once data is stored in `chroma_db/`, run a query function to test retrieval against the indexed context.

## 📂 Project Structure

The project is organized around the stages of the RAG pipeline:

| Directory/File | Purpose | Key Role |
| :--- | :--- | :--- |
| `data/` | **Source Data:** Contains raw, un-processed documents (PDFs and JSON). **Do not commit sensitive data here.** | Input for the entire system. |
| `chroma_db/` | **Vector Store:** The persistent storage directory managed by ChromaDB. | Stores embeddings and metadata; this is where retrieved context lives. |
| `intro/` | **Demonstration Scripts:** Contains foundational scripts (`01_text_retrieval.py`, etc.) that demonstrate best practices for each stage of the pipeline. | Used for PoC, testing, and understanding individual components. |
| `requirements.txt` | Lists all Python dependencies required to run the project. | Must be kept up-to-date with new libraries. |
| `.gitignore` | Specifies files/directories that Git should ignore (e.g., venv, credentials). | **Always review before committing!** |

## 🧠 Core Concepts & Architecture Deep Dive

### Retrieval-Augmented Generation (RAG)
This system is built around the RAG pattern. Instead of relying solely on the LLM's pre-trained knowledge, it *augments* its response by first retrieving factual context from your private documents.

### Key Abstractions
*   **Chunking:** We use `RecursiveCharacterTextSplitter` with a size of 500 characters and an overlap of 50. This balances context preservation with embedding chunk efficiency.
*   **Metadata Enrichment:** **Crucial for trust.** Every piece of retrieved information must carry metadata (Source File, Page Number, Author) to allow the LLM to cite its sources accurately.

### Data Flow Details
1.  **JSON Loading (`intro/01_text_retrieval.py`):** Demonstrates loading structured data from JSON files and extracting key fields for embedding.
2.  **PDF Loading (`intro/02_pdf_retrieval.py`, `intro/05_chunking.py`):** Showcases handling PDFs using both `PyPDF2` (basic metadata) and `pdfplumber` (advanced text extraction).
3.  **Embedding & Storing (`intro/04_store_embedding.py`):** This script orchestrates the embedding process, sending document chunks to Ollama and saving the resulting vectors into ChromaDB collections (`Students`, `TestPdf`).

## ⚙️ Development Workflow

### Coding Standards
*   **Type Hinting:** All new code must include comprehensive Python type hints for clarity.
*   **Modularity:** Keep scripts in `intro/` as functional demonstrations, but refactor production logic into a dedicated `src/` module once stable.

### Testing Approach
Focus on **Integration Testing**: Test the entire chain (Load $\rightarrow$ Embed $\rightarrow$ Store $\rightarrow$ Retrieve) with known inputs and assert that the retrieved context matches expectations.

## 🐛 Troubleshooting & Debugging Tips

*   **Issue:** "Embedding Model Not Found" or connection errors.
    *   **Solution:** Ensure the Ollama service is running (`ollama list`) and you have run `ollama pull <model_name>` for the model used in the scripts.
*   **Issue:** Retrieval results are too generic or irrelevant.
    *   **Solution:** Check your **chunking strategy**. The overlap might be too small, or the chunk size might be too large, causing semantic drift. Experiment with smaller chunks.

## 📚 References
*   [LangChain Documentation](https://www.langchain.com/) (For advanced chaining patterns)
*   [ChromaDB Documentation](https://www.trychroma.com/) (For vector database specifics)
*   **Internal Guides:** For deep dives, refer to the scripts in `intro/` for step-by-step examples of loading and processing different file types.
