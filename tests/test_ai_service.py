"""Tests for AI Service."""
import pytest
from services.ai_service import AIService
from config.config import Config


@pytest.fixture
def ai_service():
    """Create AI service instance for testing."""
    return AIService()


def test_ai_service_initialization(ai_service):
    """Test AI service initialization."""
    assert ai_service is not None
    assert ai_service.model is not None


def test_generate_reply_suggestions(ai_service):
    """Test reply suggestion generation."""
    message = "We have a book chapter call tomorrow"
    suggestions = ai_service.generate_reply_suggestions(message, sender="Professor")
    
    assert isinstance(suggestions, list)
    assert len(suggestions) > 0
    assert all(isinstance(s, str) for s in suggestions)


def test_translate_to_english(ai_service):
    """Test translation functionality."""
    hindi_message = "कृपया मुझे अधिक जानकारी भेजें"
    translation = ai_service.translate_to_english(hindi_message, source_language="hindi")
    
    assert isinstance(translation, str)
    assert len(translation) > 0


def test_summarize_and_suggest(ai_service):
    """Test summarize and suggest functionality."""
    user_input = "मुझे विवरण चाहिए"
    result = ai_service.summarize_and_suggest(user_input, source_language="hindi")
    
    assert isinstance(result, dict)
    assert "original" in result
    assert "translation" in result
    assert "suggestions" in result
    assert isinstance(result["suggestions"], list)

