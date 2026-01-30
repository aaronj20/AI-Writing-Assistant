import React from 'react';
import './SuggestionsPanel.css';

function SuggestionsPanel({ refinement, selectedArea, onApply, onClose }) {
  const areaLabels = {
    clarity: 'Clarity',
    tone: 'Tone',
    grammar: 'Grammar',
    ai_native: 'AI-Native Twist',
  };

  if (refinement.error) {
    return (
      <div className="suggestions-panel error">
        <button className="close-button" onClick={onClose}>×</button>
        <p>Unable to generate suggestions: {refinement.error}</p>
      </div>
    );
  }

  return (
    <div className="suggestions-panel">
      <div className="panel-header">
        <h3>Refinement Suggestions for {areaLabels[selectedArea]}</h3>
        <button className="close-button" onClick={onClose}>×</button>
      </div>

      {refinement.suggestions && refinement.suggestions.length > 0 && (
        <div className="suggestions-list">
          <h4>Specific Changes:</h4>
          {refinement.suggestions.map((suggestion, idx) => (
            <div key={idx} className="suggestion-item">
              <div className="suggestion-original">
                <strong>Original:</strong>
                <p>{suggestion.original}</p>
              </div>
              <div className="suggestion-arrow">→</div>
              <div className="suggestion-improved">
                <strong>Improved:</strong>
                <p>{suggestion.improved}</p>
              </div>
              <div className="suggestion-explanation">
                <em>{suggestion.explanation}</em>
              </div>
            </div>
          ))}
        </div>
      )}

      {refinement.rewritten_text && (
        <div className="rewritten-section">
          <h4>Full Rewritten Version:</h4>
          <div className="rewritten-text">
            {refinement.rewritten_text}
          </div>
          <button
            className="apply-button"
            onClick={() => onApply(refinement.rewritten_text)}
          >
            Apply Refinement
          </button>
        </div>
      )}
    </div>
  );
}

export default SuggestionsPanel;
