# 📚 PDF RAG Assistant

> An AI-powered document question-answering system that allows users to upload PDF files and ask questions about their content using Retrieval-Augmented Generation (RAG).

A beginner-friendly RAG application built with **Python, Streamlit, LangChain, ChromaDB, and OpenRouter**.

Upload your documents, build a searchable knowledge base, and ask questions using natural language.
---

![Python](https://img.shields.io/badge/Python-3.13%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Database-orange)
![OpenRouter](https://img.shields.io/badge/OpenRouter-LLM-purple)
![RAG](https://img.shields.io/badge/AI-RAG-blueviolet)
![GitHub](https://img.shields.io/badge/Hosted-GitHub-black)

## 🚀 Overview

**PDF RAG Assistant** is a beginner-friendly RAG application built with **Python, Streamlit, LangChain, ChromaDB, and OpenRouter**.

The application allows users to:

- 📄 Upload multiple PDF files
- ☑️ Select specific PDFs to search
- ✂️ Split PDF content into smaller chunks
- 🧠 Generate embeddings
- 🗄️ Store embeddings in ChromaDB
- 🔎 Perform semantic search
- 🤖 Generate answers using an LLM
- 📚 Display source PDF and page numbers

The project is intentionally kept simple so beginners can understand the complete RAG pipeline.

---

## ✨ Features

- 📄 Multiple PDF upload
- ☑️ Select PDFs for searching
- 🧠 Text embeddings
- 🗄️ ChromaDB vector database
- 🔎 Semantic similarity search
- 🤖 OpenRouter LLM integration
- 📚 Source PDF and page references
- 🔐 Secure API key using `.env`
- 🎨 Modern Streamlit interface
- ⚡ Beginner-friendly architecture

---
## 🖥️ Screenshots

### Main Interface

The PDF RAG Assistant provides a clean document workspace where users can upload PDF files, select documents, and build the knowledge base.

<img width="1578" height="893" alt="pdf rag ui page" src="https://github.com/user-attachments/assets/68464a95-0e69-4a5f-8642-95a1c9593616" />


### 🤖AI Question Answering

After building the knowledge base, users can ask questions about their selected PDFs. The application retrieves relevant content and generates an answer with source PDF and page information.

<img width="996" height="731" alt="second page ui" src="https://github.com/user-attachments/assets/dad27960-cb2a-4fb5-ab4c-c0f7125f36df" />

---

## 🎬 Demo

The application demonstrates the complete RAG workflow:

```text
Upload PDF
    ↓
Select Document
    ↓
Build Knowledge Base
    ↓
Extract & Chunk Text
    ↓
Generate Embeddings
    ↓
Store in ChromaDB
    ↓
Ask Question
    ↓
Semantic Search
    ↓
Retrieve Relevant Context
    ↓
Generate AI Answer
    ↓
Display Sources
```
## 🧠 How RAG Works

The application follows this pipeline:

```text
                 📄 PDF Files
                      │
                      ▼
              PDF Text Extraction
                      │
                      ▼
                Text Chunking
                      │
                      ▼
                 Embeddings
                      │
                      ▼
                  ChromaDB
              Vector Database
                      │
                      │
               User Question
                      │
                      ▼
               Query Embedding
                      │
                      ▼
              Semantic Search
                      │
                      ▼
             Relevant PDF Chunks
                      │
                      ▼
                     LLM
                      │
                      ▼
                AI Answer
                      │
                      ▼
                  Sources
```

### Complete User Workflow

```text
Upload PDFs
     ↓
Select PDFs
     ↓
Build Knowledge Base
     ↓
Extract Text
     ↓
Split Text
     ↓
Generate Embeddings
     ↓
Store in ChromaDB
     ↓
Ask Question
     ↓
Semantic Search
     ↓
Retrieve Relevant Chunks
     ↓
Generate AI Answer
     ↓
Display Sources
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Application development |
| 🎨 Streamlit | Web interface |
| 🔗 LangChain | RAG framework |
| 📄 PyPDF | PDF text extraction |
| ✂️ RecursiveCharacterTextSplitter | Text chunking |
| 🧠 OpenAI Embeddings | Text embeddings |
| 🗄️ ChromaDB | Vector database |
| 🤖 OpenRouter | LLM API |
| 🔐 python-dotenv | Environment variables |
| 🌿 Git | Version control |
| 🐙 GitHub | Source code hosting |

---

## 📁 Project Structure

```text
PDF-RAG-Assistant/
│
├── app.py              # Streamlit frontend
├── rag.py              # RAG backend
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Ignored files
└── .env.example        # Environment variable template
```

### Local files

The following files/folders are created or used locally and are **not uploaded to GitHub**:

```text
.env
venv/
chroma_db/
__pycache__/
```

---

## ⚙️ Requirements

Before running the project, install:

- Python 3.10+
- Git
- OpenRouter API key
- Internet connection

Check Python:

```bash
python --version
```

Check Git:

```bash
git --version
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/sangram-babar/PDF-RAG-Assistant.git
```

### 2. Open the project

```bash
cd PDF-RAG-Assistant
```

### 3. Create a virtual environment

#### Windows

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 OpenRouter API Setup

The OpenRouter API key is **not included in this repository**.

Create a `.env` file in the project root:

```text
PDF-RAG-Assistant/
├── .env
├── app.py
├── rag.py
└── requirements.txt
```

Add:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

You can get an API key from:

**https://openrouter.ai/**

### ⚠️ Security

Never commit your real API key to GitHub.

Your `.gitignore` should contain:

```gitignore
.env
venv/
chroma_db/
__pycache__/
*.pyc
```

If an API key is accidentally exposed, revoke it immediately and create a new one.

---

## ▶️ Run the Application

Activate your virtual environment and run:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser.

---

## 📚 How to Use

### 1. Upload PDFs

Upload one or multiple PDF files through the application.

Example:

```text
AI.pdf
Machine_Learning.pdf
Python.pdf
```

### 2. Select PDFs

Choose which documents should be searched.

Example:

```text
☑ AI.pdf
☑ Machine_Learning.pdf
☐ Python.pdf
```

Only selected PDFs are searched.

### 3. Build Knowledge Base

Click:

```text
⚡ Build Knowledge Base
```

The application:

```text
PDF
 ↓
Extract Text
 ↓
Split Text
 ↓
Generate Embeddings
 ↓
ChromaDB
```

The `chroma_db/` directory is created automatically.

### 4. Ask a Question

Example:

```text
What is supervised learning?
```

The system performs:

```text
Question
   ↓
Semantic Search
   ↓
Relevant PDF Chunks
   ↓
OpenRouter LLM
   ↓
AI Answer
```

### 5. View Sources

The application displays the source document and page information used for the answer.

Example:

```text
📚 Sources

📄 AI_RAG_Demo.pdf
Page 2
```

---

## 💬 Example Questions

Try questions such as:

```text
What is Artificial Intelligence?
```

```text
What is supervised learning?
```

```text
What is the difference between supervised and unsupervised learning?
```

```text
What is Generative AI?
```

```text
What is Retrieval-Augmented Generation?
```

```text
Why are embeddings used in RAG?
```

```text
What is the role of ChromaDB?
```

---

## 🏗️ Project Architecture

```text
                    ┌───────────────┐
                    │   PDF Files   │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  PDF Loader   │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │   Chunking    │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  Embeddings   │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │   ChromaDB    │
                    └───────┬───────┘
                            │
                            │
                     User Question
                            │
                            ▼
                    ┌───────────────┐
                    │   Retrieval   │
                    └───────┬───────┘
                            │
                            ▼
                  Relevant PDF Chunks
                            │
                            ▼
                    ┌───────────────┐
                    │  OpenRouter   │
                    │      LLM      │
                    └───────┬───────┘
                            │
                            ▼
                     Generated Answer
                            │
                            ▼
                         Sources
```

---

## 📄 File Explanation

### `app.py`

Contains the Streamlit frontend.

Responsible for:

- PDF upload
- PDF selection
- Knowledge-base creation
- Question input
- Answer display
- Source display

### `rag.py`

Contains the RAG backend.

Responsible for:

```text
PDF Loading
     ↓
Text Chunking
     ↓
Embeddings
     ↓
ChromaDB
     ↓
Semantic Search
     ↓
LLM Generation
```

### `requirements.txt`

Contains all Python dependencies required by the application.

Install them using:

```bash
pip install -r requirements.txt
```

### `.env`

Stores the private OpenRouter API key.

This file must remain local.

### `.gitignore`

Prevents private and generated files from being uploaded to GitHub.

---

## 🔐 Security

This project keeps the OpenRouter API key outside the source code using environment variables.

Never commit:

```text
.env
venv/
chroma_db/
__pycache__/
```

If a secret is accidentally pushed to GitHub:

1. Revoke the exposed API key.
2. Create a new API key.
3. Update your local `.env`.
4. Remove the secret from Git history if necessary.

---

## 🧹 Reset ChromaDB

If you want to completely rebuild the knowledge base:

1. Stop the application.
2. Delete:

```text
chroma_db/
```

3. Start the application again:

```bash
streamlit run app.py
```

4. Upload your PDFs.
5. Build the knowledge base again.

---

## 🚧 Current Limitations

This project is intentionally a small RAG implementation.

Current limitations include:

- Local ChromaDB storage
- No user authentication
- No chat history
- Basic document management
- No multi-user support
- No cloud deployment configuration

---

## 🔮 Future Improvements

Possible improvements include:

- 💬 Chat history
- 🧠 Conversation memory
- 🔎 Advanced retrieval
- 🎯 MMR retrieval
- 📊 Similarity scores
- 📚 Improved source citations
- 🗑️ Better document management
- ⚡ Duplicate embedding prevention
- 📈 RAG evaluation
- 🌐 Web search
- 🤖 Agentic RAG
- 🔐 Advanced RAG security
- ☁️ Cloud deployment
- 👥 Multi-user support

---

## 🎯 Learning Objectives

This project demonstrates the fundamentals of:

- Retrieval-Augmented Generation
- PDF document processing
- Text chunking
- Embeddings
- Vector databases
- Semantic search
- Context retrieval
- LLM integration
- Streamlit application development
- API and environment-variable management

---

## 👨‍💻 Author

**Sangram Babar**

BTech Artificial Intelligence Engineering Student

GitHub:  
https://github.com/sangram-babar

---

## ⭐ Support

If this project helped you understand RAG, consider giving the repository a ⭐ on GitHub.

---

## 📜 License

This project is created for educational and learning purposes.  
