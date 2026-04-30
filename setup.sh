#!/bin/bash
# Setup script untuk Toggle Bot (Linux/Mac)

echo ""
echo "╔════════════════════════════════════════╗"
echo "║     Toggle Bot Setup Script            ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python tidak terinstall!"
    echo "Please install Python 3.8+ dari https://www.python.org"
    exit 1
fi

python3 --version
echo "✓ Python terinstall"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Error installing dependencies"
    exit 1
fi

echo "✓ Dependencies installed"

# Install Playwright browsers
echo ""
echo "Installing Playwright browsers..."
playwright install chromium

if [ $? -ne 0 ]; then
    echo "⚠️  Warning: Playwright installation incomplete"
else
    echo "✓ Playwright browsers installed"
fi

echo ""
echo "╔════════════════════════════════════════╗"
echo "║     ✓ Setup Complete!                  ║"
echo "╚════════════════════════════════════════╝"
echo ""
echo "Untuk menjalankan bot:"
echo "  python3 bot_toggle.py"
echo ""
echo "Untuk advanced features:"
echo "  python3 advanced_bot.py"
echo ""
