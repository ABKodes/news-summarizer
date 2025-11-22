"use client";

import { useEffect, useState } from 'react';

type Article = {
  id: string;
  title: string;
  source: string;
  timestamp: string;
  summary: string;
  keywords: string[];
};

export default function Home() {
  const [articles, setArticles] = useState<Article[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchNews();
  }, []);

  const fetchNews = async () => {
    try {
      setLoading(true);
      // Ensure backend is running on port 8000
      const res = await fetch('http://localhost:8000/summaries');
      if (!res.ok) throw new Error('Failed to fetch data');
      const data = await res.json();
      setArticles(data);
    } catch (err) {
      setError('Could not load news. Is the backend running?');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-gray-100 p-8">
      <header className="mb-8 text-center">
        <h1 className="text-3xl font-bold text-gray-800">📰 Real-Time Amharic News Summarizer</h1>
        <p className="text-gray-600">AI-powered summaries of the latest events</p>
      </header>

      {loading && <div className="text-center py-20">Loading news...</div>}
      
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {articles.map((article) => (
          <div key={article.id} className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition">
            <div className="flex justify-between items-start mb-2">
              <span className="text-xs font-semibold bg-blue-100 text-blue-800 px-2 py-1 rounded">
                {article.source}
              </span>
              <span className="text-xs text-gray-500">
                {new Date(article.timestamp).toLocaleDateString()}
              </span>
            </div>
            
            <h2 className="text-xl font-bold mb-3 text-gray-900">{article.title}</h2>
            
            <div className="mb-4 bg-gray-50 p-3 rounded border-l-4 border-blue-500">
              <p className="text-sm text-gray-700 italic">"{article.summary}"</p>
            </div>
            
            <div className="flex flex-wrap gap-2 mt-auto">
              {article.keywords.map((kw, i) => (
                <span key={i} className="text-xs bg-gray-200 text-gray-700 px-2 py-1 rounded-full">
                  #{kw}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>
    </main>
  );
}