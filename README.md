# 📊 Financial Document Management with Semantic Search (RAG)

## 🚀 Overview

A production-ready FastAPI backend for managing and analyzing financial documents using AI-powered semantic search (RAG).

This system enables organizations to:

* Upload and manage financial documents (reports, invoices, contracts)
* Secure access using JWT authentication and RBAC
* Perform semantic search over documents
* Retrieve precise, relevant financial insights

---

## 🧠 Key Features

### 🔐 Authentication & Authorization

* JWT-based authentication
* Role-Based Access Control (RBAC)
* Roles: Admin, Analyst, Auditor, Client

### 📄 Document Management

* Upload financial documents (PDF)
* Store metadata:

  * document_id
  * title
  * company_name
  * document_type
  * uploaded_by
  * created_at
* Retrieve, delete, and list documents

### 🔍 Semantic Search (RAG)

* AI-powered document understanding
* Query documents using natural language
* Returns relevant financial insights instead of keyword matches

### ⚙️ Advanced RAG Pipeline

* Text extraction from PDFs
* Semantic chunking
* Embeddings using sentence-transformers
* Vector storage with Qdrant
* Cross-encoder reranking for precision
* Extractive answer generation

---

## 🏗️ System Architecture

```
User Query
   ↓
Embedding
   ↓
Vector Search (Qdrant)
   ↓
Top Results
   ↓
Reranking (CrossEncoder)
   ↓
Relevant Chunks
   ↓
Extractive Answer Generation
   ↓
Final Answer
```

---

## 🛠️ Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Qdrant (Vector DB)
* Sentence Transformers (Embeddings)
* CrossEncoder (Reranking)
* PyPDF (Text Extraction)

---

## 📡 API Endpoints

### 🔐 Auth

* `POST /auth/register`
* `POST /auth/login`

### 📄 Documents

* `POST /documents/upload`
* `GET /documents`
* `GET /documents/{id}`
* `DELETE /documents/{id}`
* `GET /documents/search` (metadata search)

### 🔐 RBAC

* `POST /roles/create`
* `POST /users/assign-role`
* `GET /users/{id}/roles`

### 🧠 RAG

* `POST /rag/init`
* `POST /rag/index/{doc_id}`
* `POST /rag/search`

---

## 🔍 Example Query

```
POST /rag/search
{
  "query": "How does the company generate revenue?"
}
```

### ✅ Example Response

```
{
  "answer": "Revenue generation comes primarily from subscription-based analytics services and consulting solutions. The company also earns revenue through software licensing.",
  "sources": [...]
}
```

---

## 🔥 Highlights

* Fully generic semantic search (no hardcoded keywords)
* Handles multi-intent queries effectively
* Clean and structured answer generation
* Production-level backend architecture

---

## ▶️ How to Run

```bash
# Create virtual environment
python -m venv venv

# Activate
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

Open Swagger UI:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📌 Future Improvements

* LLM-based answer generation
* Frontend UI (React)
* Multi-document reasoning
* Advanced financial analytics

---

## 🧑‍💻 Author

Pavan Mahindrakar

---

## ⭐ Summary

This project implements a complete RAG-based financial document intelligence system with secure APIs, semantic search, and advanced retrieval techniques, suitable for real-world enterprise use.
