#!/bin/bash
# Installation script for Web Scraper Pro

set -e

echo "🚀 Installing Web Scraper Pro..."
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "Virtual environment already exists"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Install package in development mode
echo "Installing package..."
pip install -e .

# Create .env file if not exists
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
else
    echo ".env file already exists"
fi

# Create necessary directories
echo "Creating directories..."
mkdir -p logs output results

# Test installation
echo ""
echo "Testing installation..."
python -c "from scraper import Scraper; print('✓ Import successful')"

echo ""
echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run example: python examples/basic_scraping.py"
echo "  3. Or use CLI: scraper --help"
echo ""
echo "Documentation:"
echo "  - Quick Start: QUICKSTART_ID.md"
echo "  - Full Docs: DOCS.md"
echo "  - Examples: examples/"
