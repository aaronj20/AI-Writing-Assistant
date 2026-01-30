import React, { useState } from 'react';
import './WritingCoach.css';
import TextInput from '../components/TextInput';
import FeedbackDisplay from '../components/FeedbackDisplay';
import SuggestionsPanel from '../components/SuggestionsPanel';

function WritingCoach() {
  const [text, setText] = useState('');
  const [feedback, setFeedback] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedArea, setSelectedArea] = useState(null);
  const [refinement, setRefinement] = useState(null);

  const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';

  const handleAnalyze = async () => {
    if (!text.trim()) {
      setError('Please paste some writing to analyze');
      return;
    }

    setLoading(true);
    setError(null);
    setFeedback(null);
    setRefinement(null);

    try {
      const response = await fetch(`${API_BASE_URL}/writing/analyze`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text.trim() }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to analyze writing');
      }

      const data = await response.json();
      setFeedback(data);
    } catch (err) {
      setError(err.message || 'An error occurred while analyzing your writing');
    } finally {
      setLoading(false);
    }
  };

  const handleRefine = async (area) => {
    if (!text.trim()) {
      setError('Please paste some writing to refine');
      return;
    }

    setLoading(true);
    setError(null);
    setRefinement(null);
    setSelectedArea(area);

    try {
      const response = await fetch(`${API_BASE_URL}/writing/refine`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text.trim(), area }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to refine writing');
      }

      const data = await response.json();
      setRefinement(data);
    } catch (err) {
      setError(err.message || 'An error occurred while refining your writing');
    } finally {
      setLoading(false);
    }
  };

  const handleApplyRefinement = (refinedText) => {
    setText(refinedText);
    setRefinement(null);
  };

  return (
    <div className="writing-coach-container">
      <header className="coach-header">
        <h1>✨ AI Writing Coach</h1>
        <p>Get intelligent feedback on clarity, tone, grammar, and more</p>
      </header>

      <main className="coach-main">
        <div className="coach-layout">
          <div className="input-section">
            <TextInput
              text={text}
              setText={setText}
              onAnalyze={handleAnalyze}
              loading={loading}
              characterCount={text.length}
            />
          </div>

          <div className="feedback-section">
            {error && (
              <div className="error-message">
                <span>❌ {error}</span>
              </div>
            )}

            {loading && (
              <div className="loading-spinner">
                <p>Analyzing your writing...</p>
              </div>
            )}

            {feedback && !loading && (
              <>
                <FeedbackDisplay
                  feedback={feedback}
                  onRefine={handleRefine}
                  loading={loading}
                />

                {refinement && (
                  <SuggestionsPanel
                    refinement={refinement}
                    selectedArea={selectedArea}
                    onApply={handleApplyRefinement}
                    onClose={() => setRefinement(null)}
                  />
                )}
              </>
            )}

            {!feedback && !loading && !error && (
              <div className="placeholder">
                <p>Paste your writing to get started</p>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default WritingCoach;
