from flask import Blueprint, request, jsonify
from services.hf_writing_coach import HFWritingCoach

writing_coach_bp = Blueprint('writing_coach', __name__, url_prefix='/api/writing')
coach = None

def get_coach():
    global coach
    if coach is None:
        coach = HFWritingCoach()
    return coach

@writing_coach_bp.route('/analyze', methods=['POST'])
def analyze_writing():
    """
    Endpoint to analyze writing
    Expected JSON: {"text": "writing content"}
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({"error": "Missing 'text' field"}), 400
        
        text = data['text'].strip()
        if not text:
            return jsonify({"error": "Text cannot be empty"}), 400
        
        if len(text) > 5000:
            return jsonify({"error": "Text exceeds 5000 characters"}), 400
        
        feedback = get_coach().analyze_writing(text)
        return jsonify(feedback), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@writing_coach_bp.route('/refine', methods=['POST'])
def refine_writing():
    """
    Endpoint for iterative refinement
    Expected JSON: {"text": "writing content", "area": "clarity|tone|grammar|ai_native"}
    """
    try:
        data = request.get_json()
        
        if not data or 'text' not in data or 'area' not in data:
            return jsonify({"error": "Missing 'text' or 'area' field"}), 400
        
        text = data['text'].strip()
        area = data['area'].lower()
        
        valid_areas = ['clarity', 'tone', 'grammar', 'ai_native']
        if area not in valid_areas:
            return jsonify({"error": f"Invalid area. Must be one of: {', '.join(valid_areas)}"}), 400
        
        refined = get_coach().refine_writing(text, area)
        return jsonify(refined), 200
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@writing_coach_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok"}), 200
