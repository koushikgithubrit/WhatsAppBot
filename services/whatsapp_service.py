"""WhatsApp integration service for message monitoring and sending."""
import time
import json
import os
import platform
import subprocess
from typing import Callable, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.config import Config


class WhatsAppService:
    """Service for WhatsApp Web integration."""
    
    def __init__(self, message_callback: Optional[Callable] = None):
        """
        Initialize WhatsApp service.
        
        Args:
            message_callback: Callback function to handle new messages
                             Signature: callback(sender: str, message: str, timestamp: str)
        """
        self.driver = None
        self.message_callback = message_callback
        self.last_messages = {}  # Track last seen messages
        self.session_path = Config.WHATSAPP_SESSION_PATH
        
        # Create session directory if it doesn't exist
        os.makedirs(self.session_path, exist_ok=True)
    
    def _find_chrome_path(self):
        """Find Chrome browser path on Windows."""
        if platform.system() != "Windows":
            return None
        
        possible_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe"),
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        # Try to find via registry or PATH
        try:
            result = subprocess.run(
                ["where", "chrome.exe"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip().split('\n')[0]
        except:
            pass
        
        return None
    
    def initialize(self):
        """Initialize WhatsApp Web connection."""
        try:
            chrome_options = Options()
            
            # Find Chrome path on Windows
            chrome_path = self._find_chrome_path()
            if chrome_path:
                chrome_options.binary_location = chrome_path
                print(f"Found Chrome at: {chrome_path}")
            
            if Config.WHATSAPP_HEADLESS:
                chrome_options.add_argument("--headless")
                chrome_options.add_argument("--disable-gpu")
            
            # Windows-specific options
            if platform.system() == "Windows":
                chrome_options.add_argument("--disable-gpu")
                chrome_options.add_argument("--disable-software-rasterizer")
                chrome_options.add_argument("--disable-extensions")
            
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # User data directory for session persistence
            user_data_dir = os.path.join(self.session_path, "chrome_profile")
            os.makedirs(user_data_dir, exist_ok=True)
            chrome_options.add_argument(f"--user-data-dir={os.path.abspath(user_data_dir)}")
            
            # Try to install ChromeDriver with better error handling
            try:
                print("Installing/updating ChromeDriver...")
                driver_path = ChromeDriverManager().install()
                print(f"ChromeDriver path: {driver_path}")
                
                # Verify driver exists and is executable
                if not os.path.exists(driver_path):
                    raise FileNotFoundError(f"ChromeDriver not found at: {driver_path}")
                
                service = Service(driver_path)
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
                
            except Exception as driver_error:
                print(f"ChromeDriver error: {driver_error}")
                print("\n💡 Troubleshooting tips:")
                print("   1. Make sure Google Chrome is installed")
                print("   2. Try updating Chrome to the latest version")
                print("   3. Check if ChromeDriver is compatible with your Chrome version")
                print("   4. You can still use the AI features via the web UI at http://localhost:5000")
                raise
            
            # Navigate to WhatsApp Web
            print("Opening WhatsApp Web...")
            self.driver.get("https://web.whatsapp.com")
            
            print("\n" + "="*50)
            print("Please scan the QR code to connect WhatsApp Web...")
            print("Waiting for connection...")
            print("="*50 + "\n")
            
            # Wait for WhatsApp to load (with more flexible waiting)
            try:
                # Wait for either QR code or chat list
                WebDriverWait(self.driver, 120).until(
                    lambda d: d.find_elements(By.CSS_SELECTOR, "[data-testid='chat']") or 
                             d.find_elements(By.CSS_SELECTOR, "canvas") or
                             "web.whatsapp.com" in d.current_url
                )
                
                # Check if we're connected (chat list exists)
                chats = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='chat']")
                if chats:
                    print("✅ WhatsApp Web connected successfully!")
                    return True
                else:
                    print("⚠️  WhatsApp Web loaded. Please scan the QR code if you see it.")
                    print("   The app will continue monitoring for connection...")
                    return True
                    
            except Exception as wait_error:
                print(f"⚠️  Connection timeout: {wait_error}")
                print("   WhatsApp Web may still be loading. The app will continue...")
                return True  # Return True to allow monitoring to start
            
        except Exception as e:
            error_msg = str(e)
            print(f"\n❌ Error initializing WhatsApp: {error_msg}")
            print("\n💡 Troubleshooting:")
            print("   1. Make sure Google Chrome is installed and up to date")
            print("   2. Check your internet connection")
            print("   3. Try running with WHATSAPP_HEADLESS=false in .env")
            print("   4. The AI features are still available via web UI at http://localhost:5000")
            print("\n   You can use the app without WhatsApp integration:")
            print("   - Get reply suggestions via the web UI")
            print("   - Translate messages from Hindi to English")
            print("   - Generate professional replies")
            return False
    
    def monitor_messages(self, interval: int = 2):
        """
        Monitor incoming WhatsApp messages.
        
        Args:
            interval: Check interval in seconds
        """
        if not self.driver:
            print("WhatsApp not initialized. Call initialize() first.")
            return
        
        print("Starting message monitoring...")
        
        while True:
            try:
                self._check_new_messages()
                time.sleep(interval)
            except KeyboardInterrupt:
                print("\nStopping message monitoring...")
                break
            except Exception as e:
                print(f"Error monitoring messages: {e}")
                time.sleep(interval)
    
    def _check_new_messages(self):
        """Check for new messages and trigger callback."""
        try:
            # Find all chat elements
            chats = self.driver.find_elements(By.CSS_SELECTOR, "[data-testid='chat']")
            
            for chat in chats:
                try:
                    # Get sender name
                    sender_elem = chat.find_element(By.CSS_SELECTOR, "[data-testid='cell-frame-title']")
                    sender = sender_elem.text.strip()
                    
                    # Get last message preview
                    message_elem = chat.find_element(By.CSS_SELECTOR, "[data-testid='cell-frame-secondary']")
                    message = message_elem.text.strip()
                    
                    # Get timestamp
                    timestamp_elem = chat.find_element(By.CSS_SELECTOR, "[data-testid='cell-frame-meta']")
                    timestamp = timestamp_elem.text.strip()
                    
                    # Create unique message ID
                    message_id = f"{sender}_{message}_{timestamp}"
                    
                    # Check if this is a new message
                    if message_id not in self.last_messages and message:
                        self.last_messages[message_id] = True
                        
                        # Trigger callback if provided
                        if self.message_callback:
                            self.message_callback(sender, message, timestamp)
                        
                except Exception as e:
                    # Skip chats that don't have the expected structure
                    continue
                    
        except Exception as e:
            print(f"Error checking messages: {e}")
    
    def send_message(self, contact: str, message: str) -> bool:
        """
        Send a message to a contact.
        
        Args:
            contact: Contact name or number
            message: Message to send
            
        Returns:
            True if message sent successfully, False otherwise
        """
        if not self.driver:
            print("❌ WhatsApp not initialized. Cannot send message.")
            return False
        
        try:
            # Search for contact
            search_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='chat-list-search']"))
            )
            search_box.clear()
            search_box.send_keys(contact)
            time.sleep(2)
            
            # Click on the contact
            contact_elem = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, f"[title='{contact}']"))
            )
            contact_elem.click()
            time.sleep(1)
            
            # Find message input box
            message_box = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='conversation-compose-box-input']"))
            )
            message_box.send_keys(message)
            time.sleep(0.5)
            
            # Send message
            send_button = self.driver.find_element(By.CSS_SELECTOR, "[data-testid='send']")
            send_button.click()
            
            print(f"✅ Message sent to {contact}")
            return True
            
        except Exception as e:
            print(f"❌ Error sending message: {e}")
            print("   Make sure WhatsApp Web is connected and the contact name is correct.")
            return False
    
    def close(self):
        """Close the WhatsApp connection."""
        if self.driver:
            self.driver.quit()
            print("WhatsApp connection closed.")

