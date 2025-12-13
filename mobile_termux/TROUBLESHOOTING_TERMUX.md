# 🔧 Troubleshooting Termux Mobile Bot

## Common Errors and Fixes

### ❌ Error: "Make sure you're in the project directory"

**Problem**: The script can't find the project modules.

**Solution 1: Check Your Location**
```bash
# Make sure you're in the WhatsappBot directory
pwd
# Should show: /data/data/com.termux/files/home/WhatsappBot
# or: /sdcard/WhatsappBot

# If not, navigate there:
cd ~/WhatsappBot
# or
cd /sdcard/WhatsappBot
```

**Solution 2: Check Files Exist**
```bash
# List files to verify
ls -la

# Should see:
# - services/
# - config/
# - mobile_termux/
# - .env
```

**Solution 3: Fix Imports**
```bash
# Run the fix script
chmod +x mobile_termux/fix_imports.sh
bash mobile_termux/fix_imports.sh
```

**Solution 4: Manual Fix**
```bash
# Make sure you're in project root
cd ~/WhatsappBot  # or wherever your project is

# Verify Python can find modules
python3 -c "import sys; sys.path.insert(0, '.'); from services.ai_service import AIService; print('OK')"
```

### ❌ Error: "Module not found: services"

**Problem**: Python can't find the services module.

**Fix:**
```bash
# Make sure you're in the project root
cd ~/WhatsappBot

# Install dependencies
pip install -r requirements.txt

# Test import
python3 -c "from services.ai_service import AIService; print('OK')"
```

### ❌ Error: "GEMINI_API_KEY is required"

**Problem**: API key not set in .env file.

**Fix:**
```bash
# Create .env file
nano .env

# Add this line (replace with your key):
GEMINI_API_KEY=your_actual_api_key_here

# Save: Ctrl+X, then Y, then Enter
```

### ❌ Error: "Command not found: python"

**Problem**: Python not installed or wrong command.

**Fix:**
```bash
# Install Python
pkg install python -y

# Use python3 instead
python3 mobile_termux/mobile_bot.py --message "test"
```

### ❌ Error: "No such file or directory"

**Problem**: Wrong path or file doesn't exist.

**Fix:**
```bash
# Find your project
find ~ -name "mobile_bot.py" 2>/dev/null

# Or check current location
pwd
ls -la

# Navigate to correct location
cd ~/WhatsappBot  # or /sdcard/WhatsappBot
```

## ✅ Quick Diagnostic

Run this to check everything:

```bash
# 1. Check location
echo "Current directory: $(pwd)"

# 2. Check files
echo "Files:"
ls -la | head -20

# 3. Check Python
echo "Python version:"
python3 --version

# 4. Check imports
echo "Testing imports..."
python3 -c "
import sys
import os
sys.path.insert(0, os.getcwd())
try:
    from services.ai_service import AIService
    print('✅ Imports OK')
except Exception as e:
    print(f'❌ Import error: {e}')
"

# 5. Check .env
echo "Checking .env..."
if [ -f .env ]; then
    echo "✅ .env exists"
    grep -q "GEMINI_API_KEY" .env && echo "✅ API key found" || echo "❌ API key missing"
else
    echo "❌ .env not found"
fi
```

## 🚀 Step-by-Step Fix

If nothing works, follow these steps:

### Step 1: Navigate to Project
```bash
cd ~/WhatsappBot
# or
cd /sdcard/WhatsappBot
```

### Step 2: Verify Files
```bash
ls -la mobile_termux/mobile_bot.py
ls -la services/ai_service.py
ls -la config/config.py
```

### Step 3: Install Dependencies
```bash
pip install flask flask-cors python-dotenv google-generativeai requests
```

### Step 4: Create .env
```bash
echo "GEMINI_API_KEY=your_key_here" > .env
nano .env  # Edit and add your actual key
```

### Step 5: Test
```bash
python3 mobile_termux/mobile_bot.py --message "test" --sender "Test"
```

## 💡 Still Not Working?

1. **Check Python Path**:
   ```bash
   python3 -c "import sys; print('\n'.join(sys.path))"
   ```

2. **Run from Project Root**:
   ```bash
   cd ~/WhatsappBot
   python3 mobile_termux/mobile_bot.py --message "test"
   ```

3. **Check Permissions**:
   ```bash
   chmod +x mobile_termux/mobile_bot.py
   ```

4. **Reinstall Dependencies**:
   ```bash
   pip install --upgrade --force-reinstall flask flask-cors python-dotenv google-generativeai requests
   ```

## 📞 Need More Help?

1. Check the error message carefully
2. Make sure you're in the right directory
3. Verify all files exist
4. Check .env file has API key
5. Try the diagnostic script above

