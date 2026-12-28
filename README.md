# AI PDF Chatbot using RAG

An AI-powered PDF Chatbot that allows users to upload PDF documents and ask questions about their content using Retrieval-Augmented Generation (RAG).

## Project Overview

This application extracts text from PDF files, divides the text into smaller chunks, generates embeddings, and retrieves the most relevant information based on the user's question.

Google Gemini generates answers using the retrieved PDF context.

## Features

- Upload PDF documents.
- Extract text from PDF pages.
- Split text into chunks with overlap.
- Generate embeddings using Google Gemini.
- Perform semantic search using cosine similarity.
- Retrieve the top 3 relevant chunks.
- Generate context-based answers using Gemini.
- Maintain chat history during a session.
- Cache PDF embeddings to avoid repeated processing.
- Display retrieved sources, page numbers, and similarity scores.
- Handle invalid, empty, and scanned PDFs.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Gemini Embeddings
- NumPy
- PyPDF
- Python-dotenv

## RAG Architecture

1. User uploads a PDF.
2. PDF text is extracted.
3. Extracted text is divided into chunks.
4. Gemini generates embeddings for each chunk.
5. User asks a question.
6. The question is converted into an embedding.
7. Cosine similarity finds the most relevant chunks.
8. Top 3 chunks are retrieved.
9. Gemini generates an answer using the retrieved context.

## Project Structure

```text
AI-PDF-CHATBOT/
│
├── app.py
├── test_gemini.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** `.env` is a local configuration file and must not be uploaded to GitHub. It is excluded through `.gitignore`.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saniyapatel02/AI-PDF-CHATBOT.git
cd AI-PDF-CHATBOT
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

### 5. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

### 6. Run the application

```bash
python -m streamlit run app.py
```

## Limitations

- Scanned PDFs without readable text are not supported by the current text-extraction pipeline.
- Answers depend on the content available in the uploaded PDF.
- Gemini API usage is subject to API quotas and rate limits.

## Future Improvements

- OCR support for scanned PDFs.
- Support for multiple PDF documents.
- Vector database integration.
- Source highlighting inside the PDF.
- Cloud deployment.

## Author

Saniya Patel