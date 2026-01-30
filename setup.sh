#!/bin/bash

echo "🚀 AI Writing Coach - Quick Start Setup"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Node is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required but not installed. Please install Node.js 14 or higher."
    exit 1
fi

echo "✅ Python and Node.js found"
echo ""

# Setup Backend
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "⚠️  Created .env file. Please add your Hugging Face token:"
    echo "   1. Visit https://huggingface.co/settings/tokens"
    echo "   2. Create a new token"
    echo "   3. Add it to backend/.env (HF_TOKEN=your_token_here)"
fi

cd ..
echo "✅ Backend setup complete"
echo ""

# Setup Frontend
echo "📦 Setting up frontend..."
cd frontend

# Install npm dependencies
npm install

# Create .env if it doesn't exist
if [ ! -f ".env" ]; then
    echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
fi

cd ..
echo "✅ Frontend setup complete"
echo ""

echo "======================================"
echo "✨ Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Add your Hugging Face token to backend/.env"
echo "2. In one terminal, run: cd backend && source venv/bin/activate && python app.py"
echo "3. In another terminal, run: cd frontend && npm start"
echo ""
echo "The app will open at http://localhost:3000"
