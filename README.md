# Multi-Model AI Retrieval Platform

This project is an **AI-powered search platform** that retrieves relevant **text documents** and **images** using natural language queries. It supports **Text Search**, **Image Search**, and **Hybrid Search** using **Sentence Transformers**, **CLIP**, **FAISS**, and **BM25 ranking**.

## Goal

The goal of this project is to let users search across different types of data, such as documents and images, without manually checking each file. For example, searching **“red car”** returns a car image, while searching **“fraud transaction”** returns fraud-related documents.

## Tech Stack

**Frontend:** React.js, Vite, Axios, Recharts, CSS
**Backend:** FastAPI, Python, Uvicorn
**AI/ML:** Sentence Transformers, CLIP, FAISS, BM25
**Dataset:** Preloaded text documents and images

## Features

* **Text semantic search**
* **Image search using CLIP**
* **Hybrid text-image retrieval**
* **FAISS vector indexing**
* **Preloaded dataset support**
* **Image preview**
* **Confidence score**
* **Search latency**
* **Search history**
* **System health**
* **Activity feed**
* **Modern dashboard UI**

## Project Structure

```text
multi-modal-ai-retrieval-system/
│
├── backend/
│   ├── app/
│   │   ├── dataset/
│   │   │   ├── documents.json
│   │   │   └── images/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── storage/
│   │   └── main.py
│   ├── seed_dataset.py
│   ├── run_backend.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── App.css
│   └── package.json
```

## Dataset

The project uses a **preloaded dataset**, so users do not need to upload files manually every time.

Text data is stored here:

```text
backend/app/dataset/documents.json
```

Images are stored here:

```text
backend/app/dataset/images/
```

FAISS indexes are stored here:

```text
backend/app/storage/
```

## Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python seed_dataset.py
python run_backend.py
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger API docs:

```text
http://127.0.0.1:8000/docs
```

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

## How to Test

First run the backend and frontend. Then open the frontend and click:

```text
Build FAISS Index
```

Then test these queries:

```text
red car
sports shoes
medical scan
fraud transaction
vehicle damage claim
```

Expected results:

* **red car** → Red car image
* **sports shoes** → Sports shoes image
* **medical scan** → Medical scan document/image
* **fraud transaction** → Fraud Detection Report
* **vehicle damage claim** → Insurance claim-related result

## Main APIs

```text
GET  /health
GET  /data/overview
POST /index/build
POST /search/text
POST /search/image
POST /search/hybrid
```

## Project Summary

This project demonstrates a complete **multi-modal AI retrieval workflow**. It converts text and images into embeddings, stores them in **FAISS**, and retrieves relevant results using semantic similarity. The frontend dashboard shows search results, confidence scores, latency, analytics, search history, and system health.
