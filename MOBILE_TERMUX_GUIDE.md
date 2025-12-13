# 📱 Mobile WhatsApp Bot - Termux Setup (No Android Studio!)

## 🎯 Perfect Solution for You!

Since you don't have Android Studio, I've created a **Python-based solution** that runs directly on your Android phone using **Termux** (a terminal emulator app).

**No Android Studio needed!** Just install Termux and run Python scripts!

## ✨ What You Get

- ✅ **Runs on your phone** (Termux app)
- ✅ **Reads WhatsApp messages** (via notifications)
- ✅ **Voice input** (speak in Hindi/any language)
- ✅ **AI suggestions** (professional English replies)
- ✅ **Copy to clipboard** (easy paste in WhatsApp)
- ✅ **No Android Studio** required!

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Termux on Your Phone

1. **Download Termux**:
   - **F-Droid** (recommended): https://f-droid.org/en/packages/com.termux/
   - Or search "Termux" in Google Play

2. **Open Termux** on your phone

### Step 2: Install Python and Dependencies

Copy and paste this **entire block** into Termux:

```bash
pkg update && pkg upgrade -y
pkg install python git -y
pip install flask flask-cors python-dotenv google-generativeai requests
pkg install termux-api -y
termux-setup-storage
```

### Step 3: Copy Project to Phone

**Option A: Using USB Cable**
1. Connect phone to computer
2. Copy entire `WhatsappBot` folder to phone
3. Move to: `/sdcard/WhatsappBot/`
4. In Termux:
```bash
cd /sdcard/WhatsappBot
```

**Option B: Using Git (if you have repo)**
```bash
cd ~
git clone <your-repo-url> WhatsappBot
cd WhatsappBot
```

### Step 4: Setup Configuration

```bash
# Create .env file
echo "GEMINI_API_KEY=your_api_key_here" > .env

# Or edit manually
nano .env
```

Add your Gemini API key (get from: https://makersuite.google.com/app/apikey)

### Step 5: Test It!

```bash
# Make script executable
chmod +x mobile_termux/mobile_bot.py

# Test with a message
python mobile_termux/mobile_bot.py --message "We have a book chapter call" --sender "Professor"
```

You should see AI suggestions! 🎉

## 📱 How to Use

### Method 1: Process WhatsApp Message

When you receive a message:

```bash
python mobile_termux/mobile_bot.py --message "message text" --sender "Sender Name"
```

**Example:**
```bash
python mobile_termux/mobile_bot.py \
  --message "We have a book chapter call tomorrow" \
  --sender "Professor"
```

**Output:**
```
💡 AI Suggestions:
   1. Thank you for the information. Could you please send me more details?
   2. I appreciate you letting me know. Please share additional information.
   3. Thank you. I would like more details about the call.
```

### Method 2: Voice Input (Hindi → English)

Speak what you want to say:

```bash
python mobile_termux/mobile_bot.py --voice
```

Then type what you said, or directly:
```bash
python mobile_termux/mobile_bot.py --text "मुझे विवरण चाहिए" --language "hindi"
```

**Output:**
```
📝 Translation:
   Original: मुझे विवरण चाहिए
   English: I need the details

💡 Suggestions:
   1. Could you please send me more details?
   2. I would appreciate more information.
   3. Please share additional details when available.

✅ Copied first suggestion to clipboard!
```

### Method 3: Interactive Mode

```bash
python mobile_termux/mobile_bot.py
```

Choose from menu:
1. Process WhatsApp message
2. Voice input
3. Monitor notifications

## 🎯 Typical Workflow

1. **Receive WhatsApp message** on your phone
2. **Open Termux** (swipe down notification, tap Termux)
3. **Run command**:
   ```bash
   python mobile_termux/mobile_bot.py --message "message text" --sender "Name"
   ```
4. **Get 3 AI suggestions**
5. **Copy suggestion** (first one auto-copied to clipboard)
6. **Switch to WhatsApp** → Paste → Send

## 🔧 Advanced Usage

### Create Shortcut Alias

Add to `~/.bashrc`:
```bash
alias wabot="cd ~/WhatsappBot && python mobile_termux/mobile_bot.py"
```

Then just run: `wabot --message "text" --sender "name"`

### Run in Background

```bash
nohup python mobile_termux/mobile_bot.py --monitor &
```

### Quick Commands

```bash
# Process message
wabot -m "message" -s "sender"

# Voice input
wabot -v

# Text input (Hindi)
wabot -t "मुझे जानकारी चाहिए" -l "hindi"
```

## 🔐 Required Permissions

1. **Notification Access**:
   - Settings → Apps → Termux → Notifications → Allow
   - Settings → Apps → Special Access → Notification Access → Enable Termux

2. **Storage** (auto-granted with `termux-setup-storage`)

3. **Microphone** (for voice input, if using)

## 📁 Project Structure

```
WhatsappBot/
├── mobile_termux/              # 🆕 Termux mobile bot
│   ├── mobile_bot.py           # Main bot script
│   ├── setup_termux.sh         # Setup script
│   ├── README.md               # Detailed docs
│   └── QUICK_START.md          # Quick guide
│
├── services/                   # Existing
│   └── ai_service.py          # Gemini AI
│
├── config/                     # Existing
│   └── config.py              # Configuration
│
└── [other files...]
```

## 🐛 Troubleshooting

### "Command not found: python"
```bash
# Use python3 instead
python3 mobile_termux/mobile_bot.py
```

### "Module not found"
```bash
# Install missing packages
pip install flask flask-cors python-dotenv google-generativeai requests
```

### "API key error"
```bash
# Check .env file
cat .env
# Should show: GEMINI_API_KEY=your_key_here
```

### Can't access files
```bash
# Grant storage permission
termux-setup-storage
cd /sdcard/WhatsappBot
```

### Notifications not working
```bash
# Reinstall termux-api
pkg install termux-api -y
# Grant permission in Android settings
```

## 💡 Pro Tips

1. **Add Termux to home screen** for quick access
2. **Use Termux:Widget** for one-tap commands
3. **Create aliases** for common commands
4. **Keep Termux running** in background
5. **Use split screen** (Termux + WhatsApp) for faster workflow

## ✅ You're All Set!

**No Android Studio needed!** Just:
1. ✅ Install Termux
2. ✅ Install Python packages
3. ✅ Copy project to phone
4. ✅ Run the bot!

**Try it now:**
```bash
python mobile_termux/mobile_bot.py --message "Hello" --sender "Test"
```

---

**Questions?** Check `mobile_termux/README.md` for detailed documentation!

