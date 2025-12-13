# Troubleshooting Guide

## Common Issues and Solutions

### ❌ Error: `[WinError 193] %1 is not a valid Win32 application`

This error occurs when ChromeDriver has compatibility issues with your system.

#### Solutions:

1. **Update Google Chrome**
   - Open Chrome → Settings → About Chrome
   - Update to the latest version
   - Restart Chrome

2. **Clear ChromeDriver Cache**
   ```bash
   # Delete ChromeDriver cache
   # Location: C:\Users\<YourUsername>\.wdm\drivers\chromedriver\
   # Or run:
   python -c "from webdriver_manager.chrome import ChromeDriverManager; ChromeDriverManager().install()"
   ```

3. **Manual ChromeDriver Installation**
   - Visit: https://chromedriver.chromium.org/downloads
   - Download ChromeDriver matching your Chrome version
   - Extract to a folder
   - Update `whatsapp_service.py` to use the path

4. **Check Chrome Installation**
   - Make sure Chrome is installed in one of these locations:
     - `C:\Program Files\Google\Chrome\Application\chrome.exe`
     - `C:\Program Files (x86)\Google\Chrome\Application\chrome.exe`
     - `%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe`

### ❌ Error: `ModuleNotFoundError: No module named 'webdriver_manager'`

#### Solution:
```bash
pip install --user webdriver-manager
```

### ❌ WhatsApp Web Won't Connect

#### Solutions:

1. **Check Internet Connection**
   - Make sure you can access web.whatsapp.com in your browser

2. **Disable Headless Mode**
   - Edit `.env` file
   - Set `WHATSAPP_HEADLESS=false`
   - Restart the app

3. **Clear Chrome Profile**
   - Delete `sessions/chrome_profile` folder
   - Restart the app

4. **Manual QR Code Scan**
   - The app will open WhatsApp Web
   - Scan the QR code with your phone
   - Wait for connection

### ❌ Error: `'NoneType' object has no attribute 'find_element'`

This means WhatsApp service failed to initialize.

#### Solutions:

1. **Use Web UI Instead**
   - The app still works without WhatsApp integration
   - Access: http://localhost:5000
   - You can manually paste messages and get suggestions

2. **Check Chrome/ChromeDriver**
   - Follow the WinError 193 solutions above

3. **Run Without WhatsApp**
   - The AI features work independently
   - You can get suggestions and translate messages
   - Just can't auto-monitor WhatsApp

### ⚠️ App Runs But WhatsApp Features Don't Work

The app is designed to work in two modes:

1. **Full Mode** (with WhatsApp):
   - Auto-monitors messages
   - Auto-generates suggestions
   - Can send messages

2. **Web UI Mode** (without WhatsApp):
   - Manual message input
   - Get AI suggestions
   - Translate messages
   - Copy suggestions to send manually

**Both modes work!** If WhatsApp fails, you can still use all AI features via the web UI.

### 🔧 General Troubleshooting Steps

1. **Check Dependencies**
   ```bash
   pip install --user -r requirements.txt
   ```

2. **Verify API Key**
   - Check `.env` file has `GEMINI_API_KEY=your_key_here`
   - Get key from: https://makersuite.google.com/app/apikey

3. **Check Port Availability**
   - Make sure port 5000 is not in use
   - Change `PORT=5000` in `.env` if needed

4. **View Logs**
   - Check terminal output for detailed error messages
   - Look for specific error codes

5. **Test AI Service Separately**
   ```bash
   python -c "from services.ai_service import AIService; ai = AIService(); print(ai.generate_reply_suggestions('test message', 'Test'))"
   ```

### 💡 Alternative: Use Without WhatsApp Integration

If you're having persistent Chrome/ChromeDriver issues:

1. **Use the Web UI** (http://localhost:5000)
2. **Manual Workflow**:
   - Copy message from WhatsApp
   - Paste in web UI
   - Get suggestions
   - Copy suggestion
   - Paste back in WhatsApp manually

This workflow still gives you all the AI benefits!

### 🆘 Still Having Issues?

1. Check the error message in terminal
2. Verify Chrome is installed and updated
3. Try running with `WHATSAPP_HEADLESS=false`
4. Check if you can access web.whatsapp.com in browser
5. The web UI always works - use it as a fallback!

## Quick Fixes

### Reset Everything
```bash
# Delete sessions
rm -rf sessions/
# Or on Windows:
rmdir /s sessions

# Reinstall dependencies
pip install --user -r requirements.txt

# Restart app
python app.py
```

### Test Individual Components
```bash
# Test AI service
python -c "from services.ai_service import AIService; print('AI OK')"

# Test config
python -c "from config.config import Config; print('Config OK')"

# Test imports
python -c "import app; print('App OK')"
```

