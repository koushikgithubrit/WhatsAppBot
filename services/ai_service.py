"""AI Service for message understanding and reply generation using Gemini API."""
import json
import google.generativeai as genai
from config.config import Config


class AIService:
    """Service for AI-powered message processing and reply generation."""
    
    def __init__(self):
        """Initialize the AI service with Gemini API."""
        if not Config.GEMINI_API_KEY:
            # Keep construction side-effect free so Flask can start and serve
            # health/configuration errors before credentials are installed.
            self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
            return
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)

    def _require_model(self):
        if not Config.GEMINI_API_KEY or self.model is None:
            raise RuntimeError("AI is not configured. Set GEMINI_API_KEY in the environment.")

    def _generate_content(self, prompt: str):
        self._require_model()
        try:
            return self.model.generate_content(prompt)
        except Exception as exc:
            error_text = str(exc).lower()
            if "billing" in error_text or "permission_denied" in error_text or "403" in error_text:
                raise RuntimeError(
                    "Gemini access was denied for this project. Enable Gemini API billing or use an API key from a billed project."
                ) from exc
            if "not found" in error_text or "404" in error_text:
                raise RuntimeError(
                    f"Gemini model '{Config.GEMINI_MODEL}' is unavailable to this project. Set GEMINI_MODEL to an active model."
                ) from exc
            raise RuntimeError(
                "Gemini could not complete the request. Check API key access, model availability, and network connectivity."
            ) from exc

    @property
    def is_ready(self) -> bool:
        return bool(Config.GEMINI_API_KEY) and self.model is not None

    def polish_message(self, message: str) -> dict:
        """Review an English draft and provide professional and casual rewrites."""
        if not message or not message.strip():
            raise ValueError("Message is required")
        prompt = Config.MESSAGE_POLISH_PROMPT.format(message=message.strip())
        response = self._generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```"):
            text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        try:
            result = json.loads(text)
        except json.JSONDecodeError as exc:
            raise RuntimeError("AI returned an invalid message review") from exc
        required = ("language_feedback", "professional", "casual")
        if not isinstance(result, dict) or any(not isinstance(result.get(key), str) for key in required):
            raise ValueError("AI returned an invalid message review")
        return {key: result[key] for key in required}
    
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
            
            response = self._generate_content(prompt)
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
            
        except Exception:
            raise
    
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
            
            response = self._generate_content(prompt)
            return response.text.strip()
        except Exception:
            raise
    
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
        
        return suggestions

