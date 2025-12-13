# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Get Your Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### Step 2: Setup Project

```bash
# Clone or navigate to project directory
cd WhatsappBot

# Run setup script
python setup.py

# Or use Makefile
make setup
```

### Step 3: Configure API Key

Edit the `.env` file and replace `your_gemini_api_key_here` with your actual API key:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

### Step 4: Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# Or using Makefile
make install
```

### Step 5: Run the Application

```bash
# Direct run
python app.py

# Or using Makefile
make run
```

### Step 6: Access the UI

1. Open your browser: http://localhost:5000
2. When WhatsApp Web loads, scan the QR code with your phone
3. Start using the assistant!

## 📱 How to Use

### Method 1: Get Reply Suggestions

1. Open the web UI at http://localhost:5000
2. Enter the sender name (e.g., "Professor")
3. Paste the incoming message
4. Click "Get Suggestions"
5. Choose a suggestion and click "Use This"
6. Enter contact name and click "Send via WhatsApp"

### Method 2: Multilingual Input

1. Select your language (Hindi, English, etc.)
2. Type your message in your language
3. Click "Translate & Get Suggestions"
4. Review the English translation and suggestions
5. Choose a suggestion and send

## 🐳 Using Docker

### Quick Docker Setup

```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## 🔧 Troubleshooting

### Issue: "GEMINI_API_KEY is required"
**Solution**: Make sure you've added your API key to the `.env` file

### Issue: WhatsApp Web won't connect
**Solution**: 
- Make sure Chrome is installed
- Try running with `WHATSAPP_HEADLESS=false` in `.env`
- Check if WhatsApp Web is accessible in your browser

### Issue: Port 5000 already in use
**Solution**: Change `PORT=5000` to another port in `.env` file

## 📚 Next Steps

- Read [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- Read [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
- Check [README.md](README.md) for full documentation

## 💡 Tips

- The app monitors WhatsApp messages automatically in the background
- Suggestions are generated using Gemini AI
- You can type in Hindi and get English reply suggestions
- All suggestions are manual - you choose which one to send

