# 📄 RAG Doc Chat

Chat with your PDF documents using a fully local AI — no internet, no API keys, completely private.

---

## 🏗️ Architecture

```
                        ┌─────────────────────────────────────┐
                        │           YOUR PDF FILES             │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │         PyPDFLoader                  │
                        │   reads and extracts text from PDF   │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │    RecursiveCharacterTextSplitter    │
                        │  splits text into 500 char chunks    │
                        │       with 50 char overlap           │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │   OllamaEmbeddings                   │
                        │   mxbai-embed-large:latest           │
                        │   converts chunks into vectors       │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │           ChromaDB                   │
                        │   stores vectors locally on disk     │
                        └─────────────────────────────────────┘

                        ─────── At Query Time ───────

                        ┌─────────────────────────────────────┐
                        │         User asks a question         │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │           ChromaDB                   │
                        │   finds top 3 most relevant chunks   │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │       ChatOllama                     │
                        │     qwen2.5-coder:7b                 │
                        │  generates answer from chunks only   │
                        └────────────────┬────────────────────┘
                                         │
                                         ▼
                        ┌─────────────────────────────────────┐
                        │       Streamlit UI                   │
                        │   streams answer to your browser     │
                        └─────────────────────────────────────┘
```

---

## 📁 Project Structure

```
rag-doc-chat/
├── app.py              ← Streamlit UI (main entry point)
├── ingest.py           ← loads PDF and stores in ChromaDB
├── ask.py              ← CLI to ask questions (for testing)
├── pyproject.toml      ← all dependencies (uv)
├── .env.example        ← example env file
├── .gitignore
├── data/
│   └── pdfs/           ← drop your PDFs here
└── vectorstore/        ← ChromaDB saves here (auto created)
```

---

## ⚡ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11+ | main language |
| uv | package manager |
| LangChain | connects all components |
| Ollama | runs AI models locally |
| qwen2.5-coder:7b | LLM for answering questions |
| mxbai-embed-large | converts text to vectors |
| ChromaDB | stores and searches vectors |
| Streamlit | browser UI |
| PyPDF | reads PDF files |

---

## 🚀 Setup & Run

### 1. Prerequisites

Install [Ollama](https://ollama.com) then pull the models:

```bash
ollama pull qwen2.5-coder:7b
ollama pull mxbai-embed-large:latest
```

### 2. Clone the project

```bash
git clone https://github.com/yourname/rag-doc-chat
cd rag-doc-chat
```

### 3. Install uv

```bash
# Mac/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 4. Install all dependencies

```bash
uv sync
```

### 5. Activate virtual environment

```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 6. Add your PDFs

Drop your PDF files inside the `data/pdfs/` folder.

### 7. Ingest your PDFs

```bash
python ingest.py
```

This reads your PDFs, splits them into chunks, generates embeddings and stores everything in ChromaDB. You only need to do this once per PDF!

### 8. Run the app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501` and start chatting! 🎉

---

## 🔄 How to Reset

To wipe everything and start fresh:

```bash
# delete the vector store
rm -rf vectorstore/   # Mac/Linux
rd /s /q vectorstore  # Windows

# re-ingest your PDFs
python ingest.py
```

---

## ❓ FAQ

**Q: Does it need internet?**
No! Everything runs 100% locally on your machine.

**Q: Can I add multiple PDFs?**
Yes! Just drop them all in `data/pdfs/` and run `python ingest.py`.

**Q: My PDF shows empty content?**
Your PDF is probably image-based (scanned). Use a PDF where you can select and copy text.