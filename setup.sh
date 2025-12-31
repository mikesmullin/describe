#!/bin/bash
# Setup script for the describe tool

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🚀 Setting up Describe Tool"
echo "=================================="
echo ""

# Check Python version
echo "📦 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found Python $python_version"
echo ""

# Check UV
echo "📦 Checking UV..."
if ! command -v uv &> /dev/null; then
    echo "   ❌ UV not found. Install with:"
    echo "   curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi
echo "   ✓ UV installed"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
if [ ! -d "$SCRIPT_DIR/.venv" ]; then
    cd "$SCRIPT_DIR"
    uv venv
    echo "   ✓ Virtual environment created"
else
    echo "   ✓ Virtual environment already exists"
fi
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
cd "$SCRIPT_DIR"
source .venv/bin/activate
uv pip install -e .
echo "   ✓ Dependencies installed"
echo ""

# Verify installation
echo "✅ Verifying installation..."
if describe --help > /dev/null 2>&1; then
    echo "   ✓ describe command works"
else
    echo "   ❌ describe command failed"
    exit 1
fi
echo ""

# Check for API key
echo "🔑 API Key Setup"
echo "=================================="
if [ -z "$XAI_API_KEY" ]; then
    echo "   ⚠️  XAI_API_KEY not set (needed for Grok)"
    echo "   Get your key at: https://console.x.ai/"
    echo ""
    echo "   To set it:"
    echo "   export XAI_API_KEY='xai-...'"
    echo ""
    echo "   Or add to your shell profile:"
    echo "   echo 'export XAI_API_KEY=\"xai-...\"' >> ~/.bashrc"
else
    echo "   ✓ XAI_API_KEY is set"
fi
echo ""

echo "🎉 Setup Complete!"
echo ""
echo "To get started:"
echo "  1. Activate environment: source .venv/bin/activate"
echo "  2. Try a command: describe --help"
echo "  3. See QUICKSTART.md for examples"
echo ""
