# 🔧 Quick Fix for Import Error

## The Error You're Seeing

```
X Error: Make sure you're in the project directory
Run: cd /path/to/WhatsappBot
```

## ✅ Quick Fix (3 Steps)

### Step 1: Navigate to Project Directory

```bash
# Make sure you're in the WhatsappBot folder
cd ~/WhatsappBot
# or if it's on SD card:
cd /sdcard/WhatsappBot

# Verify you're in the right place
ls
# Should see: mobile_termux/ services/ config/ etc.
```

### Step 2: Test Imports

```bash
# Run the test script
python3 mobile_termux/test_imports.py
```

This will show you exactly what's wrong.

### Step 3: Run the Bot

```bash
# Now try running the bot
python3 mobile_termux/mobile_bot.py --message "test" --sender "Test"
```

## 🔍 If Still Not Working

### Check 1: Are you in the right directory?

```bash
pwd
# Should show: /data/data/com.termux/files/home/WhatsappBot
# or: /sdcard/WhatsappBot

# If not, navigate there:
cd ~/WhatsappBot
```

### Check 2: Do the files exist?

```bash
ls services/ai_service.py
ls config/config.py
ls mobile_termux/mobile_bot.py

# All should show the files
```

### Check 3: Install dependencies

```bash
pip install flask flask-cors python-dotenv google-generativeai requests
```

### Check 4: Create .env file

```bash
# Create .env if it doesn't exist
echo "GEMINI_API_KEY=your_key_here" > .env

# Edit it
nano .env
# Add your actual API key
```

## 💡 Common Issues

### Issue: "No such file or directory"
**Fix**: Make sure you're in `~/WhatsappBot` directory

### Issue: "Module not found"
**Fix**: Run `pip install -r requirements.txt`

### Issue: "API key error"
**Fix**: Create `.env` file with your API key

## ✅ Working Example

Here's exactly what should work:

```bash
# 1. Navigate to project
cd ~/WhatsappBot

# 2. Verify location
pwd
ls mobile_termux/

# 3. Test imports
python3 mobile_termux/test_imports.py

# 4. Run bot
python3 mobile_termux/mobile_bot.py --message "Hello" --sender "Test"
```

## 🆘 Still Stuck?

Run this diagnostic:

```bash
cd ~/WhatsappBot
python3 mobile_termux/test_imports.py
```

This will tell you exactly what's wrong!

