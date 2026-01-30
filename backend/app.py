from flask import Flask
from flask_cors import CORS
from routes.writing_coach import writing_coach_bp
import os
from dotenv import load_dotenv

def create_app():
    """Create and configure Flask application"""
    load_dotenv()
    
    app = Flask(__name__)
    
    # Enable CORS
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(writing_coach_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {"error": "Endpoint not found"}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {"error": "Internal server error"}, 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5001)
