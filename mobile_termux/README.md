# 📱 Mobile WhatsApp Bot - Termux Setup (No Android Studio Needed!)

## 🎯 What This Is

A **Python-based WhatsApp bot** that runs directly on your Android phone using **Termux** (no Android Studio needed!).

## ✨ Features

- 🔔 Reads WhatsApp notifications automatically
- 🎤 Voice input (speak in Hindi/any language)
- 🤖 AI summarizes and suggests professional English replies
- ✅ Copy suggestions to clipboard
- 📱 Works directly on your phone

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Termux on Your Phone

1. **Download Termux**:
   - From F-Droid: https://f-droid.org/en/packages/com.termux/
   - Or Google Play (may be outdated, use F-Droid)

2. **Open Termux** on your phone

### Step 2: Install Python and Dependencies

Copy and paste these commands in Termux:

```bash
# Update packages
pkg update && pkg upgrade -y

# Install Python and required packages
pkg install python git -y

# Install Python packages
pip install flask flask-cors python-dotenv google-generativeai requests

# Install Android tools (for notifications)
pkg install termux-api -y
```

### Step 3: Clone/Copy Project to Phone

**Option A: Using Git (if you have the repo)**
```bash
cd ~
git clone <your-repo-url>  WhatsappBot
cd  WhatsappBot
```

**Option B: Manual Copy**
1. Copy all project files to your phone
2. Extract to: `/sdcard/WhatsappBot/`
3. In Termux:
```bash
cd /sdcard/WhatsappBot
```

### Step 4: Setup

```bash
# Create .env file
echo "GEMINI_API_KEY=your_api_key_here" > .env

# Make scripts executable
chmod +x mobile_bot.py
```

### Step 5: Grant Permissions

```bash
# Grant notification access
termux-notification-list

# Grant storage access (if needed)
termux-setup-storage
```

### Step 6: Run the Bot!

```bash
python mobile_bot.py
```

## 📱 How It Works

1. **Bot runs in Termux** (background)
2. **Reads WhatsApp notifications** via Termux API
3. **You speak** → Voice input processed
4. **AI generates suggestions** → Shows in notification
5. **You copy** → Paste in WhatsApp

## 🎤 Using Voice Input

1. Open WhatsApp chat
2. Run voice command in Termux:
```bash
python mobile_bot.py --voice
```
3. Speak your message
4. Get AI suggestions
5. Copy and paste in WhatsApp

## 🔧 Configuration

Edit `.env` file:
```bash
nano .env
```

Add your Gemini API key:
```
GEMINI_API_KEY=your_key_here
```

## 📋 Commands

```bash
# Start bot (monitors notifications)
python mobile_bot.py

# Voice input mode
python mobile_bot.py --voice

# Get suggestions for a message
python mobile_bot.py --message "We have a book chapter call" --sender "Professor"

# Help
python mobile_bot.py --help
```

## 🎯 Features

### Auto Notification Reading
- Bot monitors WhatsApp notifications
- Extracts message content
- Generates suggestions automatically

### Voice Input
- Speak in Hindi/any language
- AI translates and summarizes
- Get professional English suggestions

### Manual Mode
- Paste message manually
- Get instant suggestions
- Copy to clipboard

## 🐛 Troubleshooting

### Termux not reading notifications
```bash
# Reinstall termux-api
pkg install termux-api -y

# Grant notification access in Android settings
# Settings → Apps → Termux → Notifications → Allow
```

### Python packages not installing
```bash
# Update pip
pip install --upgrade pip

# Install individually
pip install flask
pip install google-generativeai
```

### Can't access files
```bash
# Grant storage permission
termux-setup-storage
```

## 🔒 Permissions Needed

1. **Notification Access** (for reading WhatsApp)
2. **Microphone** (for voice input)
3. **Storage** (for saving config)

## 💡 Tips

- Keep Termux running in background
- Use Termux:Widget for quick access
- Set up auto-start (optional)

## 🚀 Advanced: Auto-Start on Boot

1. Install Termux:Boot
2. Create script in `~/.termux/boot/start_bot.sh`
3. Add: `python ~/WhatsappBot/mobile_bot.py &`

---

**No Android Studio needed!** Just Termux + Python! 🎉

