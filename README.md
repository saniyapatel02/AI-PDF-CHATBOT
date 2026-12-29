# 📄 AI PDF Chatbot using Retrieval-Augmented Generation (RAG)

An AI-powered PDF Chatbot that allows users to upload PDF documents and ask questions about their content using **Retrieval-Augmented Generation (RAG)**.

The application uses Google Gemini embeddings, semantic search, and Large Language Model (LLM) generation to provide answers grounded in the uploaded document.

## 🚀 Live Demo

**Try the application:**  
https://saniyapatel02-ai-pdf-chatbot-app-zpsoo7.streamlit.app/

## 📌 Project Overview

Traditional language models may not have access to information contained in a user's private PDF documents.

This project addresses that problem using Retrieval-Augmented Generation (RAG).

The application extracts text from uploaded PDF files, divides it into smaller chunks, converts those chunks into vector embeddings, and retrieves relevant information based on the user's question.

Google Gemini then generates an answer using the retrieved document context.

## ✨ Features

- Upload PDF documents.
- Extract text from PDF pages.
- Split extracted text into overlapping chunks.
- Generate vector embeddings using Google Gemini.
- Perform semantic search using cosine similarity.
- Retrieve the top 3 most relevant chunks.
- Generate context-based answers using Gemini.
- Maintain chat history during a session.
- Cache PDF embeddings using Streamlit session state.
- Display retrieved sources, page numbers, and similarity scores.
- Handle invalid, empty, and scanned PDFs.
- Handle API errors and configure automatic retries for temporary HTTP errors.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Google Gemini API | Embeddings and answer generation |
| Gemini Embedding Model | Convert text into vector embeddings |
| NumPy | Vector operations and cosine similarity |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control and source code hosting |
| Streamlit Community Cloud | Application deployment |

## 🏗️ RAG Architecture

```mermaid
flowchart TD
    A[User uploads PDF] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Gemini Embeddings]
    D --> E[Store Embeddings in Session Cache]

    F[User asks a question] --> G[Question Embedding]
    G --> H[Cosine Similarity Search]
    E --> H
    H --> I[Retrieve Top 3 Relevant Chunks]
    I --> J[Construct Prompt with PDF Context]
    J --> K[Gemini LLM]
    K --> L[Generate Answer]
    L --> M[Display Answer and Sources]
```

## 🔄 How the Application Works

1. **Upload:** The user uploads a PDF document.
2. **Extract:** PyPDF extracts readable text from PDF pages.
3. **Chunk:** Extracted text is divided into smaller overlapping chunks.
4. **Embed:** Gemini converts each chunk into a numerical vector.
5. **Question Embedding:** The user's question is converted into a vector.
6. **Retrieve:** Cosine similarity identifies the most relevant document chunks.
7. **Context Construction:** The retrieved chunks are added to the prompt.
8. **Generate:** Gemini generates an answer using the retrieved context.
9. **Display:** The application displays the answer and retrieved source information.

## 📂 Project Structure

```text
AI-PDF-CHATBOT/
│
├── app.py
├── test_gemini.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** The `.env` file is created locally to store the Gemini API key. It is excluded from GitHub using `.gitignore`.

## ⚙️ Installation and Setup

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

Replace the placeholder with your own Gemini API key.

**Security:** Never upload your actual API key to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🧪 Testing

To verify the Gemini embedding connection, run:

```bash
python test_gemini.py
```

The test verifies the Gemini API connection and embedding generation.

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

- Source code: GitHub
- Repository: `saniyapatel02/AI-PDF-CHATBOT`
- Deployment platform: Streamlit Community Cloud
- API credentials: Configured through Streamlit Cloud Secrets

## ⚠️ Limitations

- Scanned PDFs without readable text are not supported by the current text-extraction pipeline.
- Answers depend on the information available in the uploaded PDF and retrieved context.
- Gemini API usage is subject to quotas and rate limits.
- Embedding caching currently uses Streamlit session state rather than persistent vector storage.

## 🔮 Future Improvements

- OCR support for scanned PDFs.
- Support for multiple PDF documents.
- Vector database integration using FAISS or ChromaDB.
- Source highlighting inside PDF documents.
- Persistent embedding storage.
- Improved document retrieval and evaluation.

## 👩‍💻 Author

**Saniya Patel**

GitHub: https://github.com/saniyapatel02

---

⭐ If you find this project useful, consider giving the repository a star.