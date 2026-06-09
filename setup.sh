#!/bin/bash
# Setup script for AI Customer Support Agent

echo "🚀 Setting up AI Customer Support Agent..."

# Check Python version
python --version

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install requirements
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Setup .env file
if [ ! -f ".env" ]; then
    echo "🔑 Creating .env file..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your Groq API key"
    echo "   Get one free from https://console.groq.com"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Get free Groq API key: https://console.groq.com"
echo "2. Edit .env and add your GROQ_API_KEY"
echo "3. Run: streamlit run app.py"
echo ""
