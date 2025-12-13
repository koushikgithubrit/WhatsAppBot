"""AI Service for message understanding and reply generation using Gemini API."""
import json
import google.generativeai as genai
from config.config import Config, validate_config


class AIService:
    """Service for AI-powered message processing and reply generation."""
    
    def __init__(self):
        """Initialize the AI service with Gemini API."""
        validate_config()
        genai.configure(api_key=Config.GEMINI_API_KEY)
        # Use the latest stable model
        # Try gemini-1.5-flash first (faster), then fallback to gemini-pro
        try:
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        except Exception as e:
            try:
                self.model = genai.GenerativeModel('gemini-1.5-pro')
            except:
                # Fallback to original model name
                try:
                    self.model = genai.GenerativeModel('gemini-pro')
                except:
                    # Last resort - use models/ prefix
                    self.model = genai.GenerativeModel('models/gemini-pro')
    
    def generate_reply_suggestions(self, message: str, sender: str = "", context: str = "") -> list[str]:
        """
        Generate reply suggestions for an incoming message.
        
        Args:
            message: The incoming WhatsApp message
            sender: Name/number of the sender
            context: Additional context (optional)
            
        Returns:
            List of reply suggestion strings
        """
        try:
            prompt = Config.REPLY_GENERATION_PROMPT.format(
                context=context or "No additional context",
                message=message,
                sender=sender or "Unknown",
                max_suggestions=Config.MAX_SUGGESTIONS
            )
            
            response = self.model.generate_content(prompt)
            suggestions_text = response.text.strip()
            
            # Try to parse as JSON array
            try:
                suggestions = json.loads(suggestions_text)
                if isinstance(suggestions, list):
                    return suggestions[:Config.MAX_SUGGESTIONS]
            except json.JSONDecodeError:
                # If not JSON, try to extract suggestions from text
                suggestions = self._extract_suggestions_from_text(suggestions_text)
                return suggestions[:Config.MAX_SUGGESTIONS]
            
            return []
            
        except Exception as e:
            print(f"Error generating reply suggestions: {e}")
            return ["I'll get back to you soon.", "Thank you for your message."]
    
    def translate_to_english(self, message: str, source_language: str = "auto") -> str:
        """
        Translate a message to English.
        
        Args:
            message: The message to translate
            source_language: Source language (e.g., 'hindi', 'auto' for auto-detect)
            
        Returns:
            Translated English message
        """
        if not Config.TRANSLATION_ENABLED:
            return message
        
        try:
            prompt = Config.TRANSLATION_PROMPT.format(
                source_language=source_language,
                message=message
            )
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            print(f"Error translating message: {e}")
            return message
    
    def summarize_and_suggest(self, user_input: str, source_language: str = "hindi") -> dict:
        """
        Summarize user input in another language and suggest English reply.
        
        Args:
            user_input: User's input in their language (e.g., Hindi)
            source_language: Source language
            
        Returns:
            Dictionary with 'translation' and 'suggestions'
        """
        # First translate to English
        english_translation = self.translate_to_english(user_input, source_language)
        
        # Then generate reply suggestions based on the translation
        suggestions = self.generate_reply_suggestions(
            message=english_translation,
            sender="User",
            context=f"User wants to say: {english_translation}"
        )
        
        return {
            "original": user_input,
            "translation": english_translation,
            "suggestions": suggestions
        }
    
    def _extract_suggestions_from_text(self, text: str) -> list[str]:
        """Extract reply suggestions from plain text response."""
        suggestions = []
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            # Remove numbering and quotes
            line = line.lstrip('0123456789.-) ').strip('"\'')
            if line and len(line) > 10:  # Filter out very short lines
                suggestions.append(line)
        
        return suggestions if suggestions else ["Thank you for your message."]

