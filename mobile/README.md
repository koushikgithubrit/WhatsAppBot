# Mobile WhatsApp AI Assistant - Android App

## 📱 Overview

This Android app provides AI-powered reply suggestions for WhatsApp messages on your mobile device.

## 🎯 Features

- 🔔 **Notification Listener**: Automatically detects WhatsApp messages
- 🎤 **Voice Input**: Speak in Hindi/any language
- 🤖 **AI Summarization**: Converts your voice to professional English
- 💬 **Smart Suggestions**: Get 3 AI-generated reply options
- ✅ **Easy Selection**: Tap to copy/insert suggestions

## 🛠️ Setup

### Prerequisites

1. **Android Studio** (latest version)
2. **Android SDK** (API 26+)
3. **Backend API** running (see main README)

### Installation

1. **Open in Android Studio**
   ```bash
   cd mobile
   # Open in Android Studio
   ```

2. **Configure Backend URL**
   - Edit `app/src/main/res/values/config.xml`
   - Set your backend API URL:
     ```xml
     <string name="backend_url">http://your-server-ip:5000</string>
     ```

3. **Build and Run**
   - Connect Android device or use emulator
   - Build → Run

## 🔐 Required Permissions

The app needs these permissions:

1. **Notification Access**
   - Settings → Apps → Special Access → Notification Access
   - Enable for this app

2. **Overlay Permission**
   - Settings → Apps → Special Access → Display over other apps
   - Enable for this app

3. **Microphone Permission**
   - For voice input
   - Granted on first use

4. **Internet Permission**
   - For API calls
   - Auto-granted

## 📋 App Structure

```
mobile/
├── app/
│   ├── src/main/
│   │   ├── java/com/whatsappai/
│   │   │   ├── MainActivity.kt          # Main screen
│   │   │   ├── NotificationListener.kt  # WhatsApp message detection
│   │   │   ├── VoiceInputService.kt     # Voice processing
│   │   │   ├── SuggestionOverlay.kt    # Floating suggestions UI
│   │   │   ├── ApiClient.kt             # Backend API client
│   │   │   └── models/
│   │   │       ├── Message.kt
│   │   │       └── Suggestion.kt
│   │   └── res/
│   │       ├── layout/
│   │       ├── values/
│   │       └── drawable/
│   └── AndroidManifest.xml
└── build.gradle
```

## 🚀 Usage

### First Time Setup

1. **Install the app**
2. **Grant permissions**:
   - Notification access
   - Overlay permission
   - Microphone (when needed)
3. **Configure backend URL** (if not using default)
4. **Enable the service** in app settings

### Using the App

#### Method 1: Auto Suggestions
1. Receive WhatsApp message
2. App detects notification
3. Tap floating button
4. View AI suggestions
5. Select and copy
6. Paste in WhatsApp

#### Method 2: Voice Input
1. Open WhatsApp chat
2. Tap voice button in overlay
3. Speak your message (Hindi/English)
4. Get AI suggestions
5. Select and send

## 🔧 Configuration

### Backend API URL

Edit `app/src/main/res/values/config.xml`:

```xml
<resources>
    <string name="backend_url">http://192.168.1.100:5000</string>
    <string name="api_key">your_api_key_if_needed</string>
</resources>
```

### For Local Development

If testing on emulator:
- Use `http://10.0.2.2:5000` (Android emulator special IP)

If testing on real device:
- Use your computer's IP: `http://192.168.x.x:5000`
- Make sure phone and computer are on same network

## 🐛 Troubleshooting

### App not detecting messages
- Check notification access permission
- Make sure WhatsApp notifications are enabled
- Restart the app

### Suggestions not loading
- Check internet connection
- Verify backend API is running
- Check backend URL in config

### Voice input not working
- Grant microphone permission
- Check internet (for cloud speech recognition)
- Try speaking clearly

## 📱 Building APK

```bash
cd mobile
./gradlew assembleRelease
```

APK will be in: `app/build/outputs/apk/release/`

## 🔒 Security Notes

- API keys stored in app (consider obfuscation for production)
- Use HTTPS in production
- Consider authentication for backend API

## 🚧 Development Status

- [ ] Basic app structure
- [ ] Notification listener
- [ ] Voice input
- [ ] API integration
- [ ] Suggestion overlay
- [ ] WhatsApp integration
- [ ] Testing
- [ ] Release

## 📞 Support

See main project README for backend setup and troubleshooting.

