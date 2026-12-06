"""Voice processing API endpoints for mobile app."""
from flask import Blueprint, request, jsonify
from services.ai_service import AIService

voice_bp = Blueprint('voice', __name__)
ai_service = AIService()


@voice_bp.route('/process-voice', methods=['POST'])
def process_voice():
    """
    Process voice input and generate reply suggestions.
    
    Expected payload:
    {
        "audio_data": "base64_encoded_audio",
        "language": "hindi" | "english" | "auto",
        "context": "optional context message"
    }
    """
    try:
        data = request.get_json(silent=True) or {}
        
        # For now, we'll accept text input (mobile app will do speech-to-text)
        # In future, can add audio processing here
        user_input = data.get('text', '')
        language = data.get('language', 'hindi')
        context = data.get('context', '')
        
        if not user_input:
            return jsonify({'error': 'Text input is required'}), 400
        
        # Process with AI service
        result = ai_service.summarize_and_suggest(
            user_input=user_input,
            source_language=language
        )
        
        # Add context if provided
        if context:
            # Generate suggestions based on context
            context_suggestions = ai_service.generate_reply_suggestions(
                message=context,
                sender="User",
                context=f"User wants to say: {result['translation']}"
            )
            result['context_suggestions'] = context_suggestions
        
        return jsonify(result)
        
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 503
    except Exception:
        return jsonify({'error': 'Unable to process this voice input right now.'}), 502


@voice_bp.route('/suggest-reply', methods=['POST'])
def suggest_reply():
    """
    Generate reply suggestions for an incoming WhatsApp message.
    
    Expected payload:
    {
        "message": "incoming message text",
        "sender": "sender name",
        "user_intent": "optional: what user wants to say"
    }
    """
    try:
        data = request.get_json(silent=True) or {}
        message = data.get('message', '')
        sender = data.get('sender', '')
        user_intent = data.get('user_intent', '')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Generate suggestions
        if user_intent:
            # User has specific intent, generate based on that
            suggestions = ai_service.generate_reply_suggestions(
                message=message,
                sender=sender,
                context=f"User wants to say: {user_intent}"
            )
        else:
            # Standard reply suggestions
            suggestions = ai_service.generate_reply_suggestions(
                message=message,
                sender=sender
            )
        
        return jsonify({
            'suggestions': suggestions,
            'count': len(suggestions),
            'message': message,
            'sender': sender
        })
        
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 503
    except Exception:
        return jsonify({'error': 'Unable to generate reply suggestions right now.'}), 502


@voice_bp.route('/translate-and-suggest', methods=['POST'])
def translate_and_suggest():
    """
    Translate user input and generate suggestions.
    
    Expected payload:
    {
        "text": "user input in any language",
        "source_language": "hindi" | "english" | "auto"
    }
    """
    try:
        data = request.get_json(silent=True) or {}
        text = data.get('text', '')
        source_language = data.get('source_language', data.get('language', 'hindi'))
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = ai_service.summarize_and_suggest(
            user_input=text,
            source_language=source_language
        )
        
        return jsonify(result)
        
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 503
    except Exception:
        return jsonify({'error': 'Unable to translate this message right now.'}), 502


@voice_bp.route('/polish-message', methods=['POST'])
def polish_message():
    """Review an English draft and return professional and casual alternatives."""
    data = request.get_json(silent=True) or {}
    message = data.get('message', data.get('text', ''))
    if not isinstance(message, str) or not message.strip():
        return jsonify({'error': 'Message is required'}), 400
    try:
        return jsonify(ai_service.polish_message(message))
    except ValueError as exc:
        return jsonify({'error': str(exc)}), 400
    except RuntimeError as exc:
        return jsonify({'error': str(exc)}), 503
    except Exception:
        return jsonify({'error': 'Unable to review this message right now'}), 502

