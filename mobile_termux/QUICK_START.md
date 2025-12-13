# 🚀 Quick Start - Mobile WhatsApp Bot (No Android Studio!)

## Step-by-Step Setup

### 1️⃣ Install Termux on Your Phone

- **Download from F-Droid**: https://f-droid.org/en/packages/com.termux/
- **Or search "Termux" in Google Play** (may be outdated)

### 2️⃣ Open Termux and Run Setup

Copy and paste this entire block into Termux:

```bash
# Update and install
pkg update && pkg upgrade -y
pkg install python git -y
pip install flask flask-cors python-dotenv google-generativeai requests
pkg install termux-api -y
termux-setup-storage
```

### 3️⃣ Copy Project to Phone

**Option A: Using Git (if you have repo)**
```bash
cd ~
git clone <your-repo-url>  WhatsappBot
cd  WhatsappBot
```

**Option B: Manual Copy**
1. Connect phone to computer via USB
2. Copy entire `WhatsappBot` folder to phone
3. Move to: `/sdcard/WhatsappBot/`
4. In Termux:
```bash
cd /sdcard/WhatsappBot
```

### 4️⃣ Create .env File

```bash
# Create .env file
nano .env
```

Add this (replace with your API key):
```
GEMINI_API_KEY=your_gemini_api_key_here
```

Save: `Ctrl+X`, then `Y`, then `Enter`

### 5️⃣ Test the Bot

```bash
# Make script executable
chmod +x mobile_termux/mobile_bot.py

# Test with a message
python mobile_termux/mobile_bot.py --message "We have a book chapter call" --sender "Professor"
```

### 6️⃣ Grant Permissions

1. **Notification Access**:
   - Android Settings → Apps → Termux
   - Notifications → Allow
   - Special Access → Notification Access → Enable Termux

2. **Storage** (already done with `termux-setup-storage`)

## 📱 How to Use

### Method 1: Process a Message

When you receive a WhatsApp message:

```bash
python mobile_termux/mobile_bot.py --message "message text here" --sender "Sender Name"
```

You'll get 3 AI suggestions!

### Method 2: Voice Input

Speak what you want to say (in Hindi/any language):

```bash
python mobile_termux/mobile_bot.py --voice
```

Then type what you said, or:
```bash
python mobile_termux/mobile_bot.py --text "मुझे विवरण चाहिए" --language "hindi"
```

### Method 3: Interactive Mode

```bash
python mobile_termux/mobile_bot.py
```

Choose from menu:
1. Process WhatsApp message
2. Voice input
3. Monitor notifications

## 💡 Usage Examples

### Example 1: Professor Messages You

```bash
python mobile_termux/mobile_bot.py \
  --message "We have a book chapter call tomorrow at 3 PM" \
  --sender "Professor"
```

**Output:**
```
💡 AI Suggestions:
   1. Thank you for the information. Could you please send me more details about the call?
   2. I appreciate you letting me know. Please share the meeting link and agenda.
   3. Thank you. I would like more information about the book chapter call.
```

### Example 2: You Want to Reply in Hindi

```bash
python mobile_termux/mobile_bot.py --text "मुझे अधिक जानकारी चाहिए" --language "hindi"
```

**Output:**
```
📝 Translation:
   Original: मुझे अधिक जानकारी चाहिए
   English: I need more information

💡 Suggestions:
   1. Could you please provide me with more information?
   2. I would appreciate additional details.
   3. Please share more information when available.

✅ Copied first suggestion to clipboard!
```

## 🎯 Workflow

1. **Receive WhatsApp message** on phone
2. **Open Termux** (swipe down, tap Termux)
3. **Run command** with the message
4. **Get suggestions** → Copy to clipboard
5. **Switch to WhatsApp** → Paste and send

## 🔧 Tips

### Quick Access
- Add Termux to home screen
- Use Termux:Widget for quick commands
- Create shortcuts for common commands

### Background Running
```bash
# Run in background
nohup python mobile_termux/mobile_bot.py --monitor &
```

### Create Alias
Add to `~/.bashrc`:
```bash
alias whatsapp-bot="cd ~/WhatsappBot && python mobile_termux/mobile_bot.py"
```

Then just run: `whatsapp-bot`

## 🐛 Troubleshooting

### "Command not found"
```bash
# Make sure you're in project directory
cd ~/WhatsappBot
# or
cd /sdcard/WhatsappBot
```

### "Module not found"
```bash
# Install missing packages
pip install flask flask-cors python-dotenv google-generativeai requests
```

### "API key error"
```bash
# Check .env file exists
cat .env
# Should show: GEMINI_API_KEY=your_key_here
```

### Notifications not working
```bash
# Reinstall termux-api
pkg install termux-api -y
# Then grant permission in Android settings
```

## ✅ You're Ready!

No Android Studio needed! Just Termux + Python! 🎉

**Try it now:**
```bash
python mobile_termux/mobile_bot.py --message "Hello" --sender "Test"
```

