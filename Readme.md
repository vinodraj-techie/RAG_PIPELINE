# Pure Python RAG Pipeline

A Retrieval-Augmented Generation (RAG) application built from scratch using Python. The project retrieves relevant information from PDF documents using semantic similarity and generates context-aware answers using a Large Language Model (LLM).

The objective of this project is to understand the core components of a RAG system by implementing each stage independently rather than relying on a high-level RAG framework.

## Overview

RAG combines information retrieval with language generation.

Instead of relying entirely on the knowledge learned by an LLM during training, a RAG system retrieves relevant information from external documents and provides it as context to the LLM.

This helps the LLM answer questions based on a specific knowledge source.

## Architecture

PDF Documents → Text Extraction → Preprocessing → Chunking → Embeddings → Vector Database → Retrieval → Prompt Construction → LLM Response

## Pipeline Components

### 1. Document Ingestion
- Loads PDF files from the documents/raw directory.
- Extracts text page by page using PyMuPDF.
- Preserves document names and page numbers as metadata.

### 2. Preprocessing
- Removes unnecessary whitespace.
- Cleans line breaks and formatting inconsistencies.
- Prepares extracted text for chunking.

### 3. Chunking
- Splits documents into smaller text segments.
- Uses chunk overlap to preserve context between adjacent chunks.
- Maintains source and page metadata.

### 4. Embedding Generation
- Converts text chunks into numerical vectors.
- Uses Sentence Transformers with the all-MiniLM-L6-v2 model.
- Generates embeddings for semantic similarity search.

### 5. Vector Storage
- Stores text chunks, embeddings, and metadata in ChromaDB.
- Uses persistent storage so the database can be reused between application runs.
- Uses cosine similarity for semantic search.

### 6. Retrieval
- Converts the user's question into an embedding.
- Searches the vector database for the most semantically similar chunks.
- Returns the Top-K relevant chunks with source metadata and distance scores.

### 7. Prompt Construction
- Combines retrieved document chunks with the user's question.
- Provides instructions to the LLM to answer based on the retrieved context.
- Includes source information to support traceability.

### 8. LLM Integration
- Connects to Google's Gemini API.
- Sends the question and retrieved context to the model.
- Generates a natural-language response grounded in retrieved information.

## Tech Stack

- Python
- PyMuPDF
- Sentence Transformers
- ChromaDB
- Google Gemini API
- python-dotenv
- NumPy

## Project Structure

```text
Rag_pipeline/
│
├── documents/
│   ├── raw/                 # Source PDF documents
│   └── extracted/            # Extracted/intermediate data
│
├── storage/
│   └── chroma_db/           # Persistent vector database
│
├── src/
│   ├── __init__.py
│   ├── config.py             # Configuration and paths
│   ├── ingestion.py          # PDF text extraction
│   ├── preprocessing.py       # Text cleaning
│   ├── chunking.py           # Text chunking
│   ├── embeddings.py          # Embedding generation
│   ├── vector_store.py        # ChromaDB operations
│   ├── retrieval.py            # Similarity search
│   ├── prompt_builder.py       # Prompt construction
│   ├── llm.py                 # Gemini API integration
│   └── main.py                # Pipeline orchestration
│
├── test/
│   ├── test_llm.py
│   └── text_retrival.py
│
├── .env                      # API keys and model configuration
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Rag_pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
LLM_API_KEY=your_gemini_api_key
LLM_MODEL=your_available_gemini_model
```

Replace the placeholders with your API key and an available model name.

**Never commit your `.env` file or expose your API key.**

### 6. Add PDF documents

Place your PDF files inside:

```text
documents/raw/
```

## Running the Application

Run the application from the project root:

```bash
python -m src.main
```

Once the pipeline is initialized, enter a question in the terminal.

Example:

```text
Ask a question: What is an LLM?
```

The system retrieves relevant document chunks and sends the retrieved context to the LLM to generate an answer.

Type `exit` or `quit` to stop the application.

## Testing Retrieval Without an LLM

Retrieval can be tested independently of Gemini.

Run:

```bash
python test/text_retrival.py
```

This test allows you to:

- Enter a question.
- Retrieve the Top-K matching chunks.
- Inspect the retrieved text.
- Check the source document and page number.
- Examine distance scores.

This helps verify the retrieval system independently from the LLM response-generation stage.

## How RAG Works

1. The user asks a question.
2. The question is converted into an embedding.
3. ChromaDB compares the question vector with stored document vectors.
4. The most relevant chunks are retrieved.
5. The retrieved context and question are combined into a prompt.
6. The LLM generates a response based on the provided context.

## Current Configuration

| Parameter | Value |
|---|---|
| Embedding model | all-MiniLM-L6-v2 |
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| Retrieval Top-K | 3 |
| Vector database | ChromaDB |
| Similarity metric | Cosine distance |
| LLM provider | Google Gemini |

## Limitations

- Text extraction is designed for text-based PDFs; scanned documents require OCR.
- Retrieval quality depends on chunk size, overlap, and embedding quality.
- The LLM may still produce inaccurate responses.
- API availability, rate limits, and quotas may affect generation.
- Retrieval is not guaranteed to return the correct context for every question.
- Newly added documents may require rebuilding or updating the vector index.

## Future Improvements

- Add automatic retry handling for temporary LLM API errors.
- Add document re-indexing and update detection.
- Improve chunking strategies.
- Add similarity score thresholds.
- Add citation-based responses.
- Implement conversation memory.
- Add a web interface using FastAPI.
- Explore LangChain and LangGraph implementations after understanding the pure Python pipeline.

## Learning Objective

The main goal of this project is to understand how a RAG application works internally, including document processing, embeddings, vector similarity, retrieval, prompt engineering, and LLM integration.

Built as a learning project to develop practical understanding of AI, NLP, and Retrieval-Augmented Generation systems.