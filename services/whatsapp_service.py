"""WhatsApp integration service for message monitoring and sending."""
import time
import json
import os
import platform
import subprocess
import threading
from typing import Callable, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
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
        self._driver_lock = threading.RLock()
        self.last_error = None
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
                chrome_options.add_argument("--headless=new")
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
            
            # Selenium Manager resolves a driver compatible with the installed browser.
            try:
                cached_driver = self._find_cached_chromedriver()
                if cached_driver:
                    if os.name != "nt":
                        # Some build caches preserve the download without its
                        # executable bit; ChromeDriver must be executable on Linux.
                        os.chmod(cached_driver, os.stat(cached_driver).st_mode | 0o111)
                    print(f"Using cached ChromeDriver: {cached_driver}")
                    self.driver = webdriver.Chrome(
                        service=Service(cached_driver), options=chrome_options
                    )
                else:
                    print("Starting Chrome with Selenium Manager...")
                    self.driver = webdriver.Chrome(options=chrome_options)
                
            except Exception as driver_error:
                self.last_error = f"Chrome startup failed: {driver_error}"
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
            self.last_error = f"WhatsApp startup failed: {type(e).__name__}: {error_msg}"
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

    @staticmethod
    def _find_cached_chromedriver() -> Optional[str]:
        """Find a ChromeDriver already cached by webdriver-manager."""
        cache_root = os.path.join(os.path.expanduser("~"), ".wdm", "drivers", "chromedriver")
        if not os.path.isdir(cache_root):
            return None

        executable_name = "chromedriver.exe" if platform.system() == "Windows" else "chromedriver"
        candidates = []
        for root, _, files in os.walk(cache_root):
            if executable_name in files:
                path = os.path.join(root, executable_name)
                version = next(
                    (part for part in path.replace("\\", "/").split("/")
                     if part and part[0].isdigit()),
                    "0",
                )
                candidates.append((version, path))

        if not candidates:
            return None

        def version_key(candidate):
            return tuple(int(part) for part in candidate[0].split(".") if part.isdigit())

        candidates.sort(key=version_key, reverse=True)
        return candidates[0][1]
    
    def is_connected(self) -> bool:
        """Return whether the authenticated chat list is visible."""
        if not self.driver:
            return False
        self._driver_lock.acquire()
        try:
            # WhatsApp Business updates the document title with unread counts,
            # while its sidebar selectors can change between Web releases.
            page_title = (self.driver.title or "").lower()
            if "whatsapp business" in page_title:
                return True

            # WhatsApp Web currently renders the signed-in conversation list
            # as a grid inside the sidebar; keep the older markers as fallbacks.
            for selector in (
                "#pane-side [role='grid']",
                "div[role='grid']",
                "[data-testid='chat-list']",
                "[data-testid='chatlist']",
                "#pane-side",
                "[aria-label='Chat list']",
                "[aria-label*='Chat list']",
            ):
                for element in self.driver.find_elements(By.CSS_SELECTOR, selector):
                    if element.is_displayed():
                        return True
        except Exception as exc:
            self.last_error = str(exc)
        finally:
            self._driver_lock.release()
        return False

    def status(self) -> dict:
        """Return WhatsApp browser and login state for the API/UI."""
        browser_open = self.driver is not None
        connected = self.is_connected()
        message = (
            "WhatsApp is connected."
            if connected else
            "WhatsApp Web is open. Scan the QR code in the Chrome window to connect."
            if browser_open else
            self.last_error or "WhatsApp Web is not open. Restart the app to launch it."
        )
        return {"browser_open": browser_open, "connected": connected, "message": message}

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
                if self.is_connected():
                    with self._driver_lock:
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
        
        self._driver_lock.acquire()
        stage = "opening the contact search"
        try:
            if not self.is_connected():
                self.last_error = "WhatsApp Web is open but not connected. Scan the QR code in the Chrome window, then try again."
                return False

            # Search for contact
            search_input_selectors = [
                (By.CSS_SELECTOR, "[data-testid='chat-list-search-input']"),
                (By.CSS_SELECTOR, "#side input[type='text']"),
                (By.CSS_SELECTOR, "#side [role='textbox']"),
                (By.XPATH, "//div[@aria-label='Search input textbox']"),
                (By.XPATH, "//div[@title='Search or start new chat']"),
                (By.CSS_SELECTOR, "div[role='textbox'][data-tab='3']"),
            ]
            try:
                search_box = self._find_visible_element(search_input_selectors, timeout=4)
            except Exception:
                search_button = self._find_visible_element([
                    (By.CSS_SELECTOR, "[data-testid='chat-list-search']"),
                    (By.XPATH, "//*[@aria-label='Search or start new chat']"),
                ], timeout=5)
                search_button.click()
                search_box = self._find_visible_element(search_input_selectors, timeout=5)
            if (search_box.get_attribute("contenteditable") != "true"
                    and search_box.tag_name.lower() not in ("input", "textarea")):
                search_box.click()
                editable_selectors = [
                    selector for selector in search_input_selectors
                    if "title='Search or start new chat'" not in selector[1]
                ]
                search_box = self._find_visible_element(editable_selectors, timeout=5)
            search_box.click()
            search_box.send_keys(Keys.CONTROL, "a")
            search_box.send_keys(Keys.BACKSPACE)
            search_box.send_keys(contact)
            time.sleep(2)
            
            # Click on the contact
            stage = "finding the contact in search results"
            contact_locator = (By.XPATH, f"//*[@title={self._xpath_literal(contact)}]")
            contact_elem = WebDriverWait(self.driver, 15).until(
                lambda driver: next((element for element in driver.find_elements(*contact_locator)
                                     if element.is_displayed() and element.is_enabled()), False)
            )
            contact_elem.click()
            time.sleep(1)
            
            # Find message input box
            stage = "finding the message box"
            message_box = self._find_visible_element([
                (By.CSS_SELECTOR, "[data-testid='conversation-compose-box-input']"),
                (By.CSS_SELECTOR, "#main footer [contenteditable='true']"),
                (By.CSS_SELECTOR, "#main [role='textbox'][contenteditable='true']"),
                (By.XPATH, "//*[@aria-label='Type a message']"),
            ], timeout=15)
            message_box.send_keys(message)
            time.sleep(0.5)
            
            # Send message
            stage = "clicking the send button"
            try:
                send_button = self._find_visible_element([
                    (By.CSS_SELECTOR, "[data-testid='send']"),
                    (By.CSS_SELECTOR, "button[aria-label='Send']"),
                    (By.CSS_SELECTOR, "[aria-label='Send']"),
                ], timeout=5)
                send_button.click()
            except Exception:
                message_box.send_keys(Keys.ENTER)
            
            print(f"✅ Message sent to {contact}")
            return True
            
        except Exception as e:
            print(f"❌ Error sending message: {e}")
            print("   Make sure WhatsApp Web is connected and the contact name is correct.")
            self.last_error = f"Could not send to '{contact}' while {stage} ({type(e).__name__}). Check the contact name and try again."
            return False
        finally:
            self._driver_lock.release()
    
    @staticmethod
    def _xpath_literal(value: str) -> str:
        """Quote arbitrary contact text safely for an XPath expression."""
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'
        parts = value.split("'")
        return "concat(" + ', "\'", '.join(f"'{part}'" for part in parts) + ")"

    def _find_visible_element(self, selectors, timeout: int = 10):
        """Find the first visible, enabled element from several UI selectors."""
        def find(driver):
            for by, selector in selectors:
                for element in driver.find_elements(by, selector):
                    try:
                        if element.is_displayed() and element.is_enabled():
                            return element
                    except Exception:
                        continue
            return False

        return WebDriverWait(self.driver, timeout).until(find)

    def close(self):
        """Close the WhatsApp connection."""
        if self.driver:
            self.driver.quit()
            print("WhatsApp connection closed.")

