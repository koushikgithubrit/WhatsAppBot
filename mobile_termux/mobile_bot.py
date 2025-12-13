#!/usr/bin/env python3
"""
Mobile WhatsApp AI Bot for Termux (Android)
Works directly on your phone without Android Studio!
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path

# Get the project root directory (parent of mobile_termux)
SCRIPT_DIR = Path(__file__).parent.absolute()
PROJECT_ROOT = SCRIPT_DIR.parent.absolute()

# Add project root to Python path (multiple ways to ensure it works)
paths_to_add = [
    str(PROJECT_ROOT),
    str(SCRIPT_DIR),
    os.getcwd(),  # Current working directory
]

for path in paths_to_add:
    if path and path not in sys.path:
        sys.path.insert(0, path)

try:
    from services.ai_service import AIService
    from config.config import Config
except ImportError as e:
    print("X Error importing modules!")
    print(f"   Error: {e}")
    print(f"   Script location: {SCRIPT_DIR}")
    print(f"   Project root: {PROJECT_ROOT}")
    print(f"   Current directory: {os.getcwd()}")
    print(f"   Checking if files exist...")
    
    # Check if files exist
    services_file = PROJECT_ROOT / "services" / "ai_service.py"
    config_file = PROJECT_ROOT / "config" / "config.py"
    
    print(f"   services/ai_service.py: {'EXISTS' if services_file.exists() else 'NOT FOUND'}")
    print(f"   config/config.py: {'EXISTS' if config_file.exists() else 'NOT FOUND'}")
    
    print("\nTry:")
    print("   1. Make sure you're in the WhatsappBot directory")
    print("   2. Run: cd ~/WhatsappBot")
    print("   3. Verify files exist: ls services/ config/")
    print("   4. Then run: python mobile_termux/mobile_bot.py --message 'test'")
    sys.exit(1)


class TermuxNotificationManager:
    """Manages notifications using Termux API (Android) or fallback (Windows)."""
    
    @staticmethod
    def _is_termux():
        """Check if running on Termux (Android)."""
        return os.path.exists('/data/data/com.termux/files/usr/bin/termux-notification')
    
    @staticmethod
    def show_notification(title, content, id=None):
        """Show a notification."""
        if TermuxNotificationManager._is_termux():
            # Termux (Android)
            cmd = ["termux-notification", "-t", title, "-c", content]
            if id:
                cmd.extend(["-i", str(id)])
            try:
                subprocess.run(cmd, check=True, capture_output=True)
            except:
                print(f"📢 {title}: {content}")
        else:
            # Windows/Other - just print
            print(f"\n📢 {title}")
            print(f"   {content}\n")
    
    @staticmethod
    def remove_notification(id):
        """Remove a notification."""
        if TermuxNotificationManager._is_termux():
            try:
                subprocess.run(["termux-notification-remove", str(id)], check=True)
            except:
                pass
    
    @staticmethod
    def get_clipboard():
        """Get clipboard content."""
        if TermuxNotificationManager._is_termux():
            # Termux (Android)
            try:
                result = subprocess.run(
                    ["termux-clipboard-get"],
                    capture_output=True,
                    text=True,
                    check=True
                )
                return result.stdout.strip()
            except:
                return ""
        else:
            # Windows - use pyperclip if available
            try:
                import pyperclip
                return pyperclip.paste()
            except:
                return ""
    
    @staticmethod
    def set_clipboard(text):
        """Set clipboard content."""
        if TermuxNotificationManager._is_termux():
            # Termux (Android)
            try:
                subprocess.run(
                    ["termux-clipboard-set", text],
                    check=True
                )
                return True
            except:
                return False
        else:
            # Windows - use pyperclip if available
            try:
                import pyperclip
                pyperclip.copy(text)
                return True
            except ImportError:
                print(f"💡 Suggestion (copy manually): {text}")
                return False


class VoiceInputManager:
    """Manages voice input using Termux API."""
    
    @staticmethod
    def record_audio(duration=5):
        """Record audio for specified duration."""
        try:
            # Termux doesn't have direct voice recording
            # We'll use a workaround with speech recognition
            print("🎤 Voice input mode")
            print("   Note: For best results, use Google Voice Typing in WhatsApp")
            print("   Or speak clearly and type what you said")
            return None
        except Exception as e:
            print(f"❌ Voice recording error: {e}")
            return None


class MobileWhatsAppBot:
    """Main bot class for mobile WhatsApp."""
    
    def __init__(self):
        """Initialize the bot."""
        try:
            self.ai_service = AIService()
            self.notification_manager = TermuxNotificationManager()
            self.voice_manager = VoiceInputManager()
            print("OK Mobile WhatsApp Bot initialized!")
        except Exception as e:
            print(f"❌ Initialization error: {e}")
            print("   Make sure GEMINI_API_KEY is set in .env file")
            sys.exit(1)
    
    def process_message(self, message, sender="Unknown"):
        """Process a WhatsApp message and generate suggestions."""
        print(f"\n📨 Processing message from {sender}:")
        print(f"   {message}\n")
        
        try:
            suggestions = self.ai_service.generate_reply_suggestions(
                message=message,
                sender=sender
            )
            
            print("💡 AI Suggestions:")
            for i, suggestion in enumerate(suggestions, 1):
                print(f"   {i}. {suggestion}")
            
            # Show in notification
            suggestions_text = "\n".join([f"{i}. {s}" for i, s in enumerate(suggestions, 1)])
            self.notification_manager.show_notification(
                title="💬 Reply Suggestions",
                content=f"From: {sender}\n\n{suggestions_text}",
                id="whatsapp_suggestions"
            )
            
            return suggestions
            
        except Exception as e:
            print(f"❌ Error processing message: {e}")
            return []
    
    def process_voice_input(self, text, language="hindi"):
        """Process voice/text input and generate suggestions."""
        print(f"\n🎤 Processing voice input: {text}\n")
        
        try:
            result = self.ai_service.summarize_and_suggest(
                user_input=text,
                source_language=language
            )
            
            print("📝 Translation:")
            print(f"   Original: {result['original']}")
            print(f"   English: {result['translation']}\n")
            
            print("💡 Suggestions:")
            for i, suggestion in enumerate(result['suggestions'], 1):
                print(f"   {i}. {suggestion}")
            
            # Copy first suggestion to clipboard
            if result['suggestions']:
                self.notification_manager.set_clipboard(result['suggestions'][0])
                print(f"\n✅ Copied first suggestion to clipboard!")
            
            # Show in notification
            suggestions_text = "\n".join([f"{i}. {s}" for i, s in enumerate(result['suggestions'], 1)])
            self.notification_manager.show_notification(
                title="💬 Voice Reply Suggestions",
                content=f"Translation: {result['translation']}\n\n{suggestions_text}",
                id="voice_suggestions"
            )
            
            return result
            
        except Exception as e:
            print(f"❌ Error processing voice input: {e}")
            return None
    
    def monitor_notifications(self):
        """Monitor WhatsApp notifications (simplified version)."""
        print("\n🔔 Notification monitoring mode")
        print("   This will check for WhatsApp notifications")
        print("   Press Ctrl+C to stop\n")
        
        # Note: Full notification monitoring requires Termux:API
        # For now, we'll use manual input mode
        print("📱 Manual Mode:")
        print("   1. When you receive a WhatsApp message:")
        print("   2. Copy the message text")
        print("   3. Run: python mobile_bot.py --message 'your message' --sender 'sender name'")
        print("\n   Or use voice mode:")
        print("   python mobile_bot.py --voice")
        print("\n   Waiting for manual input...")
        
        try:
            while True:
                # Check clipboard for new messages (simple approach)
                clipboard = self.notification_manager.get_clipboard()
                if clipboard and "whatsapp" in clipboard.lower():
                    print(f"\n📋 Found message in clipboard: {clipboard[:50]}...")
                    response = input("Process this message? (y/n): ")
                    if response.lower() == 'y':
                        sender = input("Sender name: ") or "Unknown"
                        self.process_message(clipboard, sender)
                
                import time
                time.sleep(5)  # Check every 5 seconds
                
        except KeyboardInterrupt:
            print("\n\n👋 Bot stopped")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Mobile WhatsApp AI Bot')
    parser.add_argument('--message', '-m', help='WhatsApp message to process')
    parser.add_argument('--sender', '-s', default='Unknown', help='Sender name')
    parser.add_argument('--voice', '-v', action='store_true', help='Voice input mode')
    parser.add_argument('--text', '-t', help='Text input (for voice translation)')
    parser.add_argument('--language', '-l', default='hindi', help='Source language')
    parser.add_argument('--monitor', action='store_true', help='Monitor notifications')
    
    args = parser.parse_args()
    
    bot = MobileWhatsAppBot()
    
    if args.voice or args.text:
        # Voice/text input mode
        if args.text:
            text = args.text
        else:
            print("🎤 Voice Input Mode")
            print("   Enter what you want to say (in Hindi/any language):")
            text = input("> ")
        
        if text:
            bot.process_voice_input(text, args.language)
        else:
            print("❌ No text provided")
    
    elif args.message:
        # Process specific message
        bot.process_message(args.message, args.sender)
    
    elif args.monitor:
        # Monitor mode
        bot.monitor_notifications()
    
    else:
        # Interactive mode
        print("\n🤖 Mobile WhatsApp AI Bot")
        print("=" * 50)
        print("\nChoose an option:")
        print("1. Process a WhatsApp message")
        print("2. Voice input (translate and suggest)")
        print("3. Monitor notifications")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ")
        
        if choice == '1':
            message = input("\nEnter WhatsApp message: ")
            sender = input("Sender name (optional): ") or "Unknown"
            bot.process_message(message, sender)
        
        elif choice == '2':
            print("\nEnter what you want to say (Hindi/any language):")
            text = input("> ")
            language = input("Language (hindi/english/auto) [hindi]: ") or "hindi"
            bot.process_voice_input(text, language)
        
        elif choice == '3':
            bot.monitor_notifications()
        
        else:
            print("👋 Goodbye!")


if __name__ == '__main__':
    main()

