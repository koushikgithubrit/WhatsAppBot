#!/data/data/com.termux/files/usr/bin/bash
# Quick fix script for import errors

echo "🔧 Fixing import issues..."

# Get the project directory
PROJECT_DIR=$(pwd)

# Check if we're in the right directory
if [ ! -f "mobile_termux/mobile_bot.py" ]; then
    echo "❌ Error: mobile_termux/mobile_bot.py not found!"
    echo "   Make sure you're in the WhatsappBot directory"
    echo "   Current directory: $PROJECT_DIR"
    exit 1
fi

echo "✅ Found project at: $PROJECT_DIR"

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating..."
    echo "GEMINI_API_KEY=your_key_here" > .env
    echo "   Please edit .env and add your API key"
fi

# Check Python path
echo ""
echo "📋 Testing imports..."
python3 -c "
import sys
from pathlib import Path
project_root = Path('.').absolute()
sys.path.insert(0, str(project_root))
try:
    from services.ai_service import AIService
    print('✅ Imports working!')
except ImportError as e:
    print(f'❌ Import error: {e}')
    print('   Try: pip install -r requirements.txt')
"

echo ""
echo "✅ Fix complete!"
echo ""
echo "💡 Now try running:"
echo "   python3 mobile_termux/mobile_bot.py --message 'test' --sender 'Test'"

