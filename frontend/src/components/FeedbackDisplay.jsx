import React from 'react';
import './FeedbackDisplay.css';

function FeedbackDisplay({ feedback, onRefine, loading }) {
  const getScoreColor = (score) => {
    if (score >= 8) return '#4caf50'; // Green
    if (score >= 6) return '#ff9800'; // Orange
    return '#f44336'; // Red
  };

  const ScoreCircle = ({ score, label }) => (
    <div className="score-item">
      <div
        className="score-circle"
        style={{ borderColor: getScoreColor(score) }}
      >
        <span className="score-value">{score}</span>
        <span className="score-max">/10</span>
      </div>
      <p className="score-label">{label}</p>
    </div>
  );

  return (
    <div className="feedback-display">
      <div className="overall-score">
        <h2>Overall Score</h2>
        <div className="score-display">
          <div className="large-score" style={{ color: getScoreColor(feedback.overall_score) }}>
            {feedback.overall_score?.toFixed(1) || 'N/A'}
          </div>
          <p className="score-summary">{feedback.summary}</p>
        </div>
      </div>

      <div className="scores-grid">
        <ScoreCircle score={feedback.clarity?.score || 0} label="Clarity" />
        <ScoreCircle score={feedback.tone?.score || 0} label="Tone" />
        <ScoreCircle score={feedback.grammar?.score || 0} label="Grammar" />
        <ScoreCircle score={feedback.ai_native?.score || 0} label="AI-Native" />
      </div>

      <div className="feedback-details">
        {['clarity', 'tone', 'grammar', 'ai_native'].map((area) => (
          <FeedbackCard
            key={area}
            area={area}
            data={feedback[area]}
            onRefine={() => onRefine(area)}
            loading={loading}
          />
        ))}
      </div>
    </div>
  );
}

function FeedbackCard({ area, data, onRefine, loading }) {
  const areaLabels = {
    clarity: '📝 Clarity',
    tone: '🎯 Tone',
    grammar: '✅ Grammar',
    ai_native: '🤖 AI-Native Twist',
  };

  return (
    <div className="feedback-card">
      <div className="card-header">
        <h3>{areaLabels[area]}</h3>
        <button
          className="refine-button"
          onClick={onRefine}
          disabled={loading}
          title={`Get refinement suggestions for ${area}`}
        >
          ✨ Refine
        </button>
      </div>

      <p className="feedback-text">{data?.feedback}</p>

      {data?.suggestions && data.suggestions.length > 0 && (
        <div className="suggestions-list">
          <strong>Quick suggestions:</strong>
          <ul>
            {data.suggestions.slice(0, 2).map((suggestion, idx) => (
              <li key={idx}>{suggestion}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default FeedbackDisplay;
