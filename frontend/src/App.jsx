import React, { useState } from 'react';

const API_BASE = 'http://localhost:5001/api';

export default function App() {
  const [text1, setText1] = useState('');
  const [text2, setText2] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const checkSimilarity = async () => {
    if (!text1.trim() || !text2.trim()) {
      alert('Please enter text in both boxes');
      return;
    }

    setLoading(true);
    try {
      const response = await fetch(`${API_BASE}/compare`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text1, text2 })
      });
      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.error('Error:', error);
      alert('Error connecting to backend. Make sure the Flask server is running on port 5001.');
    }
    setLoading(false);
  };

  const clearAll = () => {
    setText1('');
    setText2('');
    setResult(null);
  };

  return (
    <div className="container mt-5">
      <h1 className="mb-4">Text Similarity Checker</h1>
      
      <div className="row mb-3">
        <div className="col-md-6">
          <label className="form-label">Text 1</label>
          <textarea
            value={text1}
            onChange={(e) => setText1(e.target.value)}
            className="form-control"
            rows="10"
            placeholder="Enter first text here..."
          />
          <small className="text-muted">{text1.length} characters</small>
        </div>

        <div className="col-md-6">
          <label className="form-label">Text 2</label>
          <textarea
            value={text2}
            onChange={(e) => setText2(e.target.value)}
            className="form-control"
            rows="10"
            placeholder="Enter second text here..."
          />
          <small className="text-muted">{text2.length} characters</small>
        </div>
      </div>

      <div className="mb-4">
        <button 
          onClick={checkSimilarity} 
          disabled={loading}
          className="btn btn-primary me-2"
        >
          {loading ? 'Checking...' : 'Check Similarity'}
        </button>
        <button onClick={clearAll} className="btn btn-secondary">
          Clear
        </button>
      </div>

      {result && (
        <div className="card mb-4">
          <div className="card-body">
            <h5 className="card-title">Results</h5>
            
            <div className="row text-center mb-3">
              <div className="col-md-4">
                <h2>{(result.similarity_score * 100).toFixed(1)}%</h2>
                <p className="text-muted">Overall Similarity</p>
              </div>
              <div className="col-md-4">
                <h3>{(result.cosine_similarity * 100).toFixed(1)}%</h3>
                <p className="text-muted">Cosine Similarity</p>
              </div>
              <div className="col-md-4">
                <h3>{(result.jaccard_similarity * 100).toFixed(1)}%</h3>
                <p className="text-muted">Jaccard Similarity</p>
              </div>
            </div>

            <p><strong>Interpretation:</strong> {result.interpretation}</p>

            {result.common_words && result.common_words.length > 0 && (
              <div>
                <p><strong>Common words:</strong></p>
                <p>{result.common_words.join(', ')}</p>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}