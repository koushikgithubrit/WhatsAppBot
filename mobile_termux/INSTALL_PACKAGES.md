# 📦 Install Missing Packages - Quick Fix

## The Error You're Seeing

```
X Error importing services.ai_service: No module named 'google'
X Error importing config.config: No module named 'dotenv'
```

## ✅ Quick Fix (Copy & Paste This)

Run this **entire block** in Termux:

```bash
# Install all required packages
pip install google-generativeai python-dotenv flask flask-cors requests

# Verify installation
python3 -c "import google.generativeai; import dotenv; print('OK All packages installed!')"
```

## 📋 Step-by-Step

### Step 1: Install Packages

```bash
pip install google-generativeai python-dotenv flask flask-cors requests
```

### Step 2: Verify Installation

```bash
python3 -c "import google.generativeai; print('OK google-generativeai installed')"
python3 -c "import dotenv; print('OK python-dotenv installed')"
```

### Step 3: Test Again

```bash
python3 mobile_termux/test_imports.py
```

You should now see:
```
OK services.ai_service imported successfully!
OK config.config imported successfully!
```

### Step 4: Run the Bot

```bash
python3 mobile_termux/mobile_bot.py --message "test" --sender "Test"
```

## 🔧 If pip install fails

### Option 1: Upgrade pip first
```bash
pip install --upgrade pip
pip install google-generativeai python-dotenv flask flask-cors requests
```

### Option 2: Install individually
```bash
pip install google-generativeai
pip install python-dotenv
pip install flask
pip install flask-cors
pip install requests
```

### Option 3: Use requirements.txt
```bash
# If you have requirements.txt
pip install -r requirements.txt
```

## ✅ Complete Installation Command

Copy and paste this **complete block**:

```bash
# Update pip
pip install --upgrade pip

# Install all required packages
pip install google-generativeai python-dotenv flask flask-cors requests

# Test imports
python3 mobile_termux/test_imports.py

# If successful, run the bot
python3 mobile_termux/mobile_bot.py --message "Hello" --sender "Test"
```

## 🎯 What Each Package Does

- `google-generativeai` - For Gemini AI API
- `python-dotenv` - For reading .env file
- `flask` - Web framework (if using web features)
- `flask-cors` - CORS support (if using web features)
- `requests` - HTTP requests

## 💡 After Installation

Once packages are installed, you can:

1. **Test the bot:**
   ```bash
   python3 mobile_termux/mobile_bot.py --message "We have a book chapter call" --sender "Professor"
   ```

2. **Use voice input:**
   ```bash
   python3 mobile_termux/mobile_bot.py --text "मुझे विवरण चाहिए" --language "hindi"
   ```

3. **Interactive mode:**
   ```bash
   python3 mobile_termux/mobile_bot.py
   ```

## 🐛 Still Having Issues?

If installation fails:

1. **Check internet connection**
2. **Try with --user flag:**
   ```bash
   pip install --user google-generativeai python-dotenv flask flask-cors requests
   ```

3. **Check Python version:**
   ```bash
   python3 --version
   # Should be Python 3.8 or higher
   ```

