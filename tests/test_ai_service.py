"""Tests for AI Service."""
import pytest
from services.ai_service import AIService


@pytest.fixture
def ai_service():
    """Create AI service instance for testing."""
    return AIService()


def test_ai_service_initialization(ai_service):
    """Test AI service initialization without requiring a configured API key."""
    assert ai_service is not None
    assert ai_service.model is not None


def test_generate_reply_suggestions(ai_service):
    """Test reply suggestion generation using a deterministic model response."""
    class Response:
        text = '["Thanks for letting me know. I will be ready for the call.", "Could you please share the agenda?"]'

    ai_service._generate_content = lambda prompt: Response()
    suggestions = ai_service.generate_reply_suggestions(
        "We have a book chapter call tomorrow", sender="Professor"
    )

    assert isinstance(suggestions, list)
    assert len(suggestions) == 2
    assert all(isinstance(suggestion, str) for suggestion in suggestions)


def test_translate_to_english(ai_service):
    """Test translation functionality using a deterministic model response."""
    class Response:
        text = "I will be there tomorrow."

    ai_service._generate_content = lambda prompt: Response()
    translation = ai_service.translate_to_english(
        "Hindi message for translation", source_language="hindi"
    )

    assert translation == "I will be there tomorrow."


def test_summarize_and_suggest(ai_service):
    """Test translation followed by reply suggestion generation."""
    responses = iter(("I will be there tomorrow.", '["Thank you, see you then."]'))

    class Response:
        def __init__(self, text):
            self.text = text

    ai_service._generate_content = lambda prompt: Response(next(responses))
    user_input = "Hindi message to translate"
    result = ai_service.summarize_and_suggest(user_input, source_language="hindi")

    assert result == {
        "original": user_input,
        "translation": "I will be there tomorrow.",
        "suggestions": ["Thank you, see you then."],
    }
