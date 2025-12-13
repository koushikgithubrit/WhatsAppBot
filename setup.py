"""Setup script for WhatsApp AI Reply Assistant."""
import os
import shutil

def create_env_file():
    """Create .env file from .env.example if it doesn't exist."""
    if not os.path.exists('.env'):
        env_content = """# Google Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# WhatsApp Configuration
WHATSAPP_SESSION_PATH=./sessions
WHATSAPP_HEADLESS=false

# Application Configuration
FLASK_ENV=development
FLASK_DEBUG=true
PORT=5000

# AI Configuration
MAX_SUGGESTIONS=3
LANGUAGE_PREFERENCE=en
TRANSLATION_ENABLED=true
"""
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created .env file. Please add your GEMINI_API_KEY!")
    else:
        print("ℹ️  .env file already exists.")

def create_directories():
    """Create necessary directories."""
    directories = ['sessions', 'logs', 'sessions/chrome_profile']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print("✅ Created necessary directories.")

if __name__ == '__main__':
    print("🚀 Setting up WhatsApp AI Reply Assistant...")
    create_directories()
    create_env_file()
    print("\n✨ Setup complete!")
    print("\n📝 Next steps:")
    print("   1. Edit .env file and add your GEMINI_API_KEY")
    print("   2. Install dependencies: pip install -r requirements.txt")
    print("   3. Run the app: python app.py")

