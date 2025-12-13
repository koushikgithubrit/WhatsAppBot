# 📱 Mobile WhatsApp AI Assistant

## 🎯 What This Is

A **mobile Android app** that:
- 🔔 Detects WhatsApp messages automatically
- 🎤 Lets you speak in Hindi/any language
- 🤖 AI summarizes what you want to say
- 💬 Suggests professional English replies
- ✅ You select and send manually

## 🏗️ Architecture

```
Mobile App (Android)
    ↓
Notification Listener (reads WhatsApp)
    ↓
Voice Input (Speech-to-Text)
    ↓
Backend API (Flask + Gemini AI)
    ↓
Suggestion Overlay (shows options)
    ↓
User selects → WhatsApp
```

## 📋 Project Structure

```
WhatsappBot/
├── mobile/                    # Android app (NEW)
│   └── app/
│       └── src/main/
│           └── java/com/whatsappai/
│               ├── MainActivity.kt
│               ├── NotificationListener.kt
│               ├── ApiClient.kt
│               └── ...
│
├── backend/                   # Backend API (UPDATED)
│   └── api/
│       └── voice.py          # Mobile API endpoints
│
└── [existing files...]
```

## 🚀 Quick Start

### Step 1: Backend Setup (Already Done!)

Your Flask backend is ready. Just make sure it's running:

```bash
python app.py
```

The backend now has mobile API endpoints at `/api/mobile/`

### Step 2: Android App Setup

1. **Install Android Studio**
   - Download from: https://developer.android.com/studio

2. **Open Project**
   ```bash
   cd mobile
   # Open in Android Studio
   ```

3. **Configure Backend URL**
   - Edit `ApiClient.kt`
   - Change `BASE_URL` to your computer's IP:
     ```kotlin
     private const val BASE_URL = "http://192.168.1.100:5000/api/mobile"
     ```

4. **Build and Run**
   - Connect Android device
   - Click Run in Android Studio

### Step 3: Grant Permissions

When app opens:
1. **Notification Access**: Tap button → Enable in settings
2. **Overlay Permission**: Tap button → Enable in settings
3. **Microphone**: Granted on first voice use

## 📱 How It Works

### Scenario 1: Auto Suggestions

1. You receive WhatsApp message: "We have a book chapter call"
2. App detects notification
3. Floating button appears
4. Tap button → Get 3 AI suggestions
5. Select one → Copy to clipboard
6. Paste in WhatsApp → Send

### Scenario 2: Voice Input

1. Open WhatsApp chat
2. Tap voice button in app
3. Speak: "मुझे विवरण चाहिए" (Hindi)
4. AI processes:
   - Translates to English
   - Summarizes intent
   - Generates professional reply
5. Shows 3 suggestions
6. Select and send

## 🔧 Configuration

### Backend URL

**For Emulator:**
```kotlin
private const val BASE_URL = "http://10.0.2.2:5000/api/mobile"
```

**For Real Device:**
```kotlin
private const val BASE_URL = "http://192.168.1.100:5000/api/mobile"
```
(Replace with your computer's IP)

### Find Your Computer's IP

**Windows:**
```bash
ipconfig
# Look for IPv4 Address
```

**Mac/Linux:**
```bash
ifconfig
# or
ip addr show
```

## 🎯 Features

### ✅ Implemented
- [x] Backend API with voice endpoints
- [x] Android app structure
- [x] Notification listener service
- [x] Voice input (Speech-to-Text)
- [x] API client for backend
- [x] Permission management

### 🚧 To Implement
- [ ] Suggestion overlay UI
- [ ] WhatsApp message extraction
- [ ] Clipboard integration
- [ ] Testing and refinement

## 📖 API Endpoints

### POST `/api/mobile/translate-and-suggest`
Process voice/text input and get suggestions.

**Request:**
```json
{
  "text": "मुझे विवरण चाहिए",
  "source_language": "hindi"
}
```

**Response:**
```json
{
  "original": "मुझे विवरण चाहिए",
  "translation": "I need the details",
  "suggestions": [
    "Could you please send me more details?",
    "I would appreciate more information.",
    "Please share additional details when available."
  ]
}
```

### POST `/api/mobile/suggest-reply`
Get reply suggestions for incoming message.

**Request:**
```json
{
  "message": "We have a book chapter call",
  "sender": "Professor",
  "user_intent": "I want details"
}
```

**Response:**
```json
{
  "suggestions": [
    "Thank you for the information. Could you please send me more details?",
    "I appreciate you letting me know. Please share additional information.",
    "Thank you. I would like more details about this."
  ],
  "count": 3
}
```

## 🐛 Troubleshooting

### App not detecting messages
- Check notification access permission
- Make sure WhatsApp notifications are enabled
- Restart the app

### Can't connect to backend
- Check backend is running: `python app.py`
- Verify IP address in `ApiClient.kt`
- Check phone and computer on same network
- Try emulator IP: `10.0.2.2:5000`

### Voice not working
- Grant microphone permission
- Check internet connection
- Try speaking clearly

## 📱 Building APK

```bash
cd mobile
./gradlew assembleRelease
```

APK location: `app/build/outputs/apk/release/app-release.apk`

## 🔒 Security Notes

- Use HTTPS in production
- Consider API authentication
- Don't commit API keys

## 🎓 Next Steps

1. Complete suggestion overlay UI
2. Add WhatsApp message parsing
3. Implement clipboard integration
4. Test on real device
5. Polish UI/UX
6. Release to Play Store (optional)

## 📞 Support

- Backend issues: See main README
- Android issues: Check Android Studio logs
- API issues: Check Flask server logs

---

**Ready to build?** Start with Android Studio setup! 🚀

