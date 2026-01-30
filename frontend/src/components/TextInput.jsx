import React from 'react';
import './TextInput.css';

function TextInput({ text, setText, onAnalyze, loading, characterCount }) {
  return (
    <div className="text-input-section">
      <div className="input-header">
        <label htmlFor="text-input">Paste Your Writing</label>
        <span className="char-count">{characterCount} / 5000</span>
      </div>
      
      <textarea
        id="text-input"
        className="text-input"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Paste your article, email, blog post, or any writing you'd like feedback on..."
        maxLength="5000"
        disabled={loading}
      />
      
      <button
        className="analyze-button"
        onClick={onAnalyze}
        disabled={loading || !text.trim()}
      >
        {loading ? 'Analyzing...' : 'Analyze Writing'}
      </button>
    </div>
  );
}

export default TextInput;
