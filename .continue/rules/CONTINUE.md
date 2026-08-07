# 📚 Project Guide: RAG System Development

This document serves as a comprehensive guide for developers working on this Retrieval-Augmented Generation (RAG) system. It outlines the architecture, development workflow, and core concepts used across data ingestion, embedding, and retrieval stages.

---

## 🚀 1. Project Overview

### ✨ Purpose
The primary goal of this project is to build a robust Question Answering system that can retrieve relevant context from diverse, proprietary data sources (PDFs and structured JSON files) and use that context to answer user queries accurately. It implements the core pipeline of an enterprise-grade RAG application.

### 🛠️ Key Technologies Used
*   **Framework:** LangChain (Orchestration)
*   **Vector Database:** ChromaDB (Persistence and Retrieval)
*   **Embedding Model:** Ollama/Local Models (e.g., `all-minilm`, `nomic-text`)
*   **Data Sources:** PDF files (`PyPDF2`, `pdfplumber`), JSON files.
*   **Python Libraries:** `langchain`, `chromadb`, `pypdf`, `pdfplumber`, `python-dotenv`.

### 🏗️ High-Level Architecture
The system follows a standard RAG pattern:
1.  **Loading:** Data is loaded from various sources (PDFs, JSON).
2.  **Chunking/Splitting:** Large documents are split into smaller, manageable chunks (`RecursiveCharacterTextSplitter`).
3.  **Embedding:** Each chunk of text is converted into a high-dimensional vector embedding using an LLM provider (Ollama in this case).
4.  **Storing:** The vectors and their associated metadata/text are persisted into the ChromaDB collection.
5.  **Retrieval:** When a query arrives, it is embedded, used to search ChromaDB for the most similar context chunks, which are then passed to an LLM prompt for final answer generation (though the final QA step logic isn't fully detailed in the provided files, the retrieval backbone is strong).

---

## 🛠️ 2. Getting Started

### ✅ Prerequisites
Before running any code, ensure you have:
1.  **Python 3.8+**: The project relies on modern Python features.
2.  **Ollama Running:** The local embedding model must be accessible via Ollama (e.g., `ollama run nomic-text`).
3.  **Dependencies:** Install all required packages listed in `requirements.txt`.

### 📥 Installation Instructions
1.  Navigate to the project root directory.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up environment variables (if necessary):
    *   Create a `.env` file in the root directory.
    *   Populate it with keys like `OPENAI_KEY_OLLAMA`, `BASE_URL`, etc., if required by your specific model setup.

### 💡 Basic Usage Examples (Conceptual)
The core workflow involves running ingestion scripts first, then querying:

1.  **Ingestion (Data Preparation):** Run the relevant script to embed and store data (e.g., using logic from `intro/04_store_embedding.py`).
2.  **Querying:** Execute a query against the populated ChromaDB instance (e.g., running test queries similar to those in `intro/04_store_embedding.py`).

### 🧪 Running Tests
*   **Unit Tests:** If unit tests are available, run them via your testing framework (e.g., `pytest`).
*   **Data Flow Validation:** For validating the RAG pipeline, execute the scripts in sequence: **Text Loading $\rightarrow$ Embedding $\rightarrow$ Storing/Querying**.

---

## 📁 3. Project Structure

The project is organized modularly by the ingestion step.

| Directory/File | Purpose | Key Contents/Notes |
| :--- | :--- | :--- |
| `data/` | Contains raw, source documents for testing and development. | Includes `.pdf`, `.json` files (`students.json`, `test_data.pdf`). **These are inputs.** |
| `chroma_db/` | Persistent storage directory for the vector database. | Contains collection data (`Students`, `TestPdf`). This must be populated by scripts. |
| `intro/` | Directory containing educational or foundational scripts demonstrating different pipeline stages. | Contains files like `01_text_retrieval.py`, `02_pdf_retrieval.py`, etc., illustrating best practices for each step. |
| `requirements.txt` | Lists all Python dependencies required to run the project. | Includes libraries like `langchain`, `chromadb`, `pypdf`, etc. |
| `.gitignore` | Specifies files and directories that Git should ignore (e.g., virtual environments, `.env`). | **Crucial:** Ensures secrets and build artifacts are never committed. |

---

## ⚙️ 4. Development Workflow

### 🖋️ Coding Standards & Conventions
*   **Imports:** Use absolute imports where possible. Group standard library, third-party, and local imports.
*   **Type Hinting:** Use Python type hints extensively (e.g., `list[str]`, `dict[str, Any]`) to improve code readability and maintainability.
*   **Readability:** Focus on clear variable naming that reflects the data's origin (e.g., `student_id` vs just `id`).

### 🧪 Testing Approach
The current structure suggests a **Proof-of-Concept (PoC) / Scripting approach**. For robust development:
1.  **Isolate Components:** Treat each step (Loading, Chunking, Embedding) as a separate, testable unit.
2.  **Mock Dependencies:** When testing embedding or storage logic, mock the external service calls (e.g., mocking `OllamaEmbeddings` or Chroma client methods).

### 🏗️ Build and Deployment Process
*   **Development:** Run scripts directly (e.g., `python intro/04_store_embedding.py`).
*   **Productionization:** The final, production-ready code should be refactored out of the `intro/` directory into a primary application module (e.g., `src/main.py`) and orchestrated via a main entry point.

### 🤝 Contribution Guidelines
1.  Always check the `.gitignore` before committing changes.
2.  When adding new functionality, update this guide (`CONTINUE.md`) first to document the change.
3.  If modifying data loading, test against both JSON and PDF sources to ensure cross-compatibility.

---

## 🧠 5. Key Concepts

*   **Embedding:** The process of converting unstructured text into numerical vectors that capture semantic meaning. Higher quality embeddings lead to better retrieval accuracy.
*   **Chunking Strategy:** Using `RecursiveCharacterTextSplitter` is the recommended default, as it attempts to keep related content together while respecting size limits (`chunk_size=500`).
*   **Metadata Enrichment:** **Critical Concept.** Always ensure that every piece of retrieved context (document chunk) carries rich metadata (Source File, Page Number, Author). This allows for better citation and debugging.
*   **Vector Similarity Search:** The mechanism by which the query vector is compared against stored vectors to find the *closest* matches in semantic space.

---

## 📋 6. Common Tasks

### 1. Ingesting a New PDF Document
1.  Place the PDF into `data/`.
2.  Update the script (e.g., in `intro/04_store_embedding.py`) to point to the new file path.
3.  Run the ingestion script, ensuring the ChromaDB client handles creation or updating of collections if needed.

### 2. Querying with Filters (Advanced Retrieval)
To restrict results based on known attributes (like in `student_collection.query(...)`):
*   Ensure your source data has a consistent structure for filtering metadata fields (e.g., always include `"major": "Sport Science"`).
*   Use the `where` clause provided by ChromaDB's query method.

### 3. Handling JSON Structure Changes
If the schema of `students.json` changes:
1.  Update the extraction logic in the relevant script (e.g., manually adjusting which keys are pulled into `student_id`, etc.).
2.  Re-run the embedding process to correctly map new data points.

---

## 🐛 7. Troubleshooting

| Issue | Potential Cause(s) | Solution |
| :--- | :--- | :--- |
| **"Embedding Model Not Found"** | Ollama service is down or the model hasn't been pulled locally. | Run `ollama pull nomic-text` (or your required model) and ensure the Ollama server is running before execution. |
| **Empty/Garbled Text in Chunks** | The PDF structure is complex, or the page extraction failed. | Try using `pdfplumber` exclusively for testing text extraction reliability on problematic PDFs. Check metadata fields like `/Author`. |
| **Incorrect Retrieval Results** | 1. Poor chunk size selection. 2. Missing filtering context. | Adjust `chunk_size` (try smaller values) or verify that the query explicitly passes filters (`where={...}`) if the user's intent is narrow. |

---

## 📚 8. References
*   **LangChain Documentation:** For advanced chaining and orchestration patterns.
*   **ChromaDB Docs:** For specific details on client usage, indexing, and filtering capabilities.
*   **PDF Handling Best Practices:** Review the differences between `PyPDF2` (for basic reading) and `pdfplumber` (for layout analysis).