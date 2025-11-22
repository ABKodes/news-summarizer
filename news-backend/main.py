import os
import requests
import nltk
from typing import List
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# --- 1. AUTO-FIX: Download required NLTK data automatically ---
# This prevents the "Resource punkt not found" error
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    print("⬇️ Downloading missing NLTK data (punkt)...")
    nltk.download('punkt')
    nltk.download('punkt_tab')

# Import Sumy after NLTK check
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words

# --- 2. Setup App & Config ---
app = FastAPI(title="Amharic News Summarizer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all origins (e.g., localhost:3000)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

NEWS_API_KEY = "79d532822b93432d9343bcdacc927fb1" 
NEWS_URL = "https://newsapi.org/v2/everything"

class ArticleSummary(BaseModel):
    id: str
    title: str
    source: str
    timestamp: str
    summary: str
    keywords: List[str]

# --- 3. Safe Helper Functions ---
def safe_summarize(text: str) -> str:
    """Summarizes text, but falls back to simple slicing if it fails."""
    if not text: return "No content."
    try:
        parser = PlaintextParser.from_string(text, Tokenizer("english"))
        stemmer = Stemmer("english")
        summarizer = TextRankSummarizer(stemmer)
        summarizer.stop_words = get_stop_words("english")
        summary_sentences = summarizer(parser.document, 2)
        return " ".join([str(s) for s in summary_sentences])
    except Exception as e:
        print(f"⚠️ Summarization error: {e}")
        return text[:200] + "..." # Fallback: just return first 200 chars

def safe_keywords(text: str) -> List[str]:
    try:
        words = [w for w in text.split() if len(w) > 6]
        return list(set(words))[:4]
    except:
        return ["News", "General"]

# --- 4. Endpoints ---
@app.get("/")
def read_root():
    return {"status": "online", "message": "Backend is running."}

@app.get("/summaries", response_model=List[ArticleSummary])
async def get_summaries(query: str = "technology"):
    print(f"🔍 Fetching news for: {query}...")
    
    try:
        # Attempt to call external API
        response = requests.get(NEWS_URL, params={
            "q": query,
            "apiKey": NEWS_API_KEY,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 5
        })
        response.raise_for_status()
        data = response.json()
        
        articles = data.get("articles", [])
        results = []

        for idx, article in enumerate(articles):
            content = article.get("content") or article.get("description") or ""
            results.append(ArticleSummary(
                id=f"api-{idx}",
                title=article.get("title", "No Title"),
                source=article.get("source", {}).get("name", "Unknown"),
                timestamp=article.get("publishedAt", datetime.now().isoformat()),
                summary=safe_summarize(content),
                keywords=safe_keywords(content)
            ))
            
        return results

    except Exception as e:
        print(f"❌ API Error: {e}")
        print("⚠️ Serving Backup Data...")
        # RETURN BACKUP DATA INSTEAD OF CRASHING
        return [
            ArticleSummary(
                id="backup-1",
                title="Backend Connected (Backup Mode)",
                source="System",
                timestamp=datetime.now().isoformat(),
                summary="If you see this, the backend is running! The external NewsAPI might be down or the key is limited, but your full-stack app is working.",
                keywords=["Success", "Backup", "Test"]
            ),
            ArticleSummary(
                id="backup-2",
                title="Sample News Article",
                source="Demo",
                timestamp=datetime.now().isoformat(),
                summary="This is a sample summary to demonstrate how the UI looks properly populated with text.",
                keywords=["Demo", "UI"]
            )
        ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)