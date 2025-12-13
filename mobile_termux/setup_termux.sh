#!/data/data/com.termux/files/usr/bin/bash
# Setup script for Mobile WhatsApp Bot on Termux

echo "🚀 Setting up Mobile WhatsApp Bot on Termux..."
echo ""

# Update packages
echo "📦 Updating packages..."
pkg update -y && pkg upgrade -y

# Install required packages
echo "📦 Installing Python and dependencies..."
pkg install python git -y

# Install Python packages
echo "📦 Installing Python packages..."
pip install --upgrade pip
pip install flask flask-cors python-dotenv google-generativeai requests

# Install Termux API (for notifications)
echo "📦 Installing Termux API..."
pkg install termux-api -y

# Setup storage access
echo "📁 Setting up storage access..."
termux-setup-storage

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "   1. Copy your project files to: ~/WhatsappBot/"
echo "   2. Create .env file with your GEMINI_API_KEY"
echo "   3. Run: python mobile_termux/mobile_bot.py"
echo ""
echo "🔐 Don't forget to grant notification access:"
echo "   Settings → Apps → Termux → Notifications → Allow"

