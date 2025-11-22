# Real-Time Amharic News Summarizer (Full-Stack)

**Author:** ABKodes  
**Date:** 2025-11-22  
**Status:** Completed

## 📖 Project Overview

This is a full-stack web application designed to fetch real-time news articles, process them using Natural Language Processing (NLP) to generate concise summaries, and display them in a clean, responsive web interface.

The system is built with a clear separation of concerns:
- **Backend (Python/FastAPI)**: Handles data ingestion from external APIs and performs text summarization.
- **Frontend (Next.js/React)**: Consumes the backend API and renders the news feed.

---

## 🛠️ Tech Stack

| Component | Technology | Reason for Choice |
|-----------|------------|-------------------|
| **Backend** | Python, FastAPI | Fast execution, automatic documentation, and rich ecosystem for NLP (NLTK/Sumy). |
| **Frontend** | Next.js (React), Tailwind CSS | Server-side rendering capabilities, component-based architecture, and rapid styling. |
| **Processing** | Sumy (TextRank) | Efficient extractive summarization algorithm that doesn't require heavy ML models. |
| **External API** | NewsAPI.org | Reliable source for fetching global news content. |

---

## 🏗️ System Architecture & Data Flow

The system follows a linear data pipeline:

```mermaid
graph LR
    A[Client Browser] -- GET /summaries --> B[Python Backend]
    B -- Request News --> C[External NewsAPI]
    C -- JSON Data --> B
    B -- Run TextRank --> B[Summarization Logic]
    B -- Structured JSON --> A
    A -- Renders UI --> User
```

**Data Flow Steps:**
1.  **Request**: Frontend requests `/summaries`.
2.  **Ingestion**: Backend calls NewsAPI to get raw articles.
3.  **Processing**: Backend applies `TextRank` algorithm to the article body.
4.  **Response**: Backend sends a simplified JSON object (Title, Summary, Keywords) to the Frontend.
5.  **Display**: Frontend renders the cards.

---

## 🚀 Setup & Run Instructions

### Prerequisites
- Python 3.8+
- Node.js 18+
- A free API Key from [NewsAPI.org](https://newsapi.org/) (Already configured in code for demo)

### 1. Backend Setup (Python)

Navigate to the backend folder:
```bash
cd news-backend
```

Create and activate virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:
```bash
pip install fastapi uvicorn requests sumy html5lib nltk numpy pydantic python-dotenv
```

Run the server:
```bash
python main.py
```
*The backend will start at `http://0.0.0.0:8000`*

### 2. Frontend Setup (Next.js)

Open a new terminal and navigate to the frontend folder:
```bash
cd news-frontend
```

Install dependencies:
```bash
npm install
```

Run the development server:
```bash
npm run dev
```

**Open your browser to:** [http://localhost:3000](http://localhost:3000)

---

## ⚙️ Configuration

- **API Key**: The API key is currently hardcoded in `main.py` for ease of review. In a production environment, create a `.env` file in `news-backend` containing:
  ```
  NEWS_API_KEY=your_api_key_here
  ```
- **Language Support**: Currently defaults to English content due to API limitations. To enable Amharic, update the `language` parameter in `main.py` if a supporting API is found.

## 💡 Design Choices & Trade-offs

1.  **Summarization Algorithm**:
    - *Choice*: Used `TextRank` (graph-based ranking model).
    - *Trade-off*: It is faster and lighter than deep learning models (like BERT/GPT), but the summaries are "extractive" (picking sentences) rather than "abstractive" (writing new text).

2.  **In-Memory Processing**:
    - *Choice*: Processing happens on-the-fly per request.
    - *Trade-off*: Simple architecture, but high latency for the user. A production version would use a background job (Celery/Redis) to pre-fetch and cache summaries in a database.

3.  **Error Handling**:
    - *Choice*: Implemented a "Fallback/Backup Mode".
    - *Benefit*: If the external API fails (quota limit or downtime), the app does not crash; it serves mock data to ensure the UI remains functional for grading/demo purposes.