"""Configuration management for WhatsApp AI Reply Assistant."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration."""
    
    # Gemini API
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    
    # Flask Configuration
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "true").lower() == "true"
    PORT = int(os.getenv("PORT", 5000))
    
    # WhatsApp Configuration
    WHATSAPP_SESSION_PATH = os.getenv("WHATSAPP_SESSION_PATH", "./sessions")
    WHATSAPP_HEADLESS = os.getenv(
        "WHATSAPP_HEADLESS", "false" if os.name == "nt" else "true"
    ).lower() == "true"
    
    # AI Configuration
    MAX_SUGGESTIONS = int(os.getenv("MAX_SUGGESTIONS", 3))
    LANGUAGE_PREFERENCE = os.getenv("LANGUAGE_PREFERENCE", "en")
    TRANSLATION_ENABLED = os.getenv("TRANSLATION_ENABLED", "true").lower() == "true"
    
    # Prompt Templates
    REPLY_GENERATION_PROMPT = """You are a helpful assistant that generates professional and appropriate WhatsApp message replies.

Context: {context}
Incoming Message: {message}
Sender: {sender}

Generate {max_suggestions} professional, concise, and appropriate reply suggestions in English.
Each reply should be:
- Professional and respectful
- Contextually appropriate
- Concise (under 100 words)
- Natural and conversational

Format your response as a JSON array of strings, where each string is a reply suggestion.
Example: ["Thank you for the information. Could you please send me more details?", "I appreciate you letting me know. Please share additional information when available."]

Reply suggestions:"""

    TRANSLATION_PROMPT = """Translate the following message from {source_language} to professional English, maintaining the original meaning and tone:

Message: {message}

Provide only the English translation, nothing else."""

    MESSAGE_POLISH_PROMPT = """You are an English writing assistant. Review the user's draft and return valid JSON with these keys:
"language_feedback": a short note about grammar, clarity, and wording that could sound unintentionally harsh or emotionally insensitive; describe likely impact without judging the writer,
"professional": a polished professional version,
"casual": a polished natural casual version.
Preserve the user's intent and facts. Do not invent context. If wording is already fine, say so briefly. Return only JSON.

Draft: {message}"""


# Validate required configuration
def validate_config():
    """Validate that required configuration is present."""
    if not Config.GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is required. Please set it in .env file.")
    return True

