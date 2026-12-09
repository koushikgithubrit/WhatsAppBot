"""Main Flask application for WhatsApp AI Reply Assistant."""
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import threading
import time
from services.ai_service import AIService
from services.whatsapp_service import WhatsAppService
from config.config import Config

app = Flask(__name__)
CORS(app)  # Enable CORS for mobile app

# Register mobile API blueprints
try:
    import sys
    import os
    # Add backend directory to path
    backend_path = os.path.join(os.path.dirname(__file__), 'backend')
    if os.path.exists(backend_path):
        sys.path.insert(0, backend_path)
        from api.voice import voice_bp
        app.register_blueprint(voice_bp, url_prefix='/api/mobile')
        print("✅ Mobile API endpoints registered at /api/mobile")
except ImportError as e:
    # If backend.api doesn't exist yet, continue without it
    print(f"⚠️  Mobile API not available: {e}")
    print("   Backend API endpoints will be created when needed")

# Initialize services
ai_service = AIService()
whatsapp_service = None
whatsapp_thread = None


def handle_new_message(sender: str, message: str, timestamp: str):
    """Callback function for new WhatsApp messages."""
    print(f"\n📨 New message from {sender}: {message}")
    
    # Generate reply suggestions
    suggestions = ai_service.generate_reply_suggestions(
        message=message,
        sender=sender,
        context=f"Message received at {timestamp}"
    )
    
    print(f"💡 Suggested replies:")
    for i, suggestion in enumerate(suggestions, 1):
        print(f"   {i}. {suggestion}")


@app.route('/')
def index():
    """Render the main UI."""
    return render_template('index.html')


@app.route('/mobile')
def mobile():
    """Render mobile-optimized UI."""
    return render_template('index.html')  # Same UI, mobile-responsive


@app.route('/api/suggestions', methods=['POST'])
def get_suggestions():
    """API endpoint to get reply suggestions for a message."""
    try:
        data = request.get_json(silent=True) or {}
        message = data.get('message', '')
        sender = data.get('sender', '')
        context = data.get('context', '')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        suggestions = ai_service.generate_reply_suggestions(
            message=message,
            sender=sender,
            context=context
        )
        
        return jsonify({
            'suggestions': suggestions,
            'count': len(suggestions)
        })
        
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 503
    except Exception:
        return jsonify({'error': 'Unable to generate suggestions right now.'}), 502


@app.route('/api/translate', methods=['POST'])
def translate_message():
    """API endpoint to translate and suggest replies."""
    try:
        data = request.get_json(silent=True) or {}
        user_input = data.get('message', '')
        source_language = data.get('language', 'hindi')
        
        if not user_input:
            return jsonify({'error': 'Message is required'}), 400
        
        result = ai_service.summarize_and_suggest(
            user_input=user_input,
            source_language=source_language
        )
        
        return jsonify(result)
        
    except RuntimeError as e:
        return jsonify({'error': str(e)}), 503
    except Exception:
        return jsonify({'error': 'Unable to translate this message right now.'}), 502


@app.route('/api/send', methods=['POST'])
def send_message():
    """API endpoint to send a WhatsApp message."""
    try:
        data = request.get_json(silent=True) or {}
        contact = data.get('contact', '')
        message = data.get('message', '')
        
        if not contact or not message:
            return jsonify({'error': 'Contact and message are required'}), 400
        
        if not whatsapp_service:
            return jsonify({
                'error': 'WhatsApp Web could not start. Check the app terminal for a ChromeDriver startup error, then restart the app.'
            }), 503

        if not whatsapp_service.is_connected():
            return jsonify({'error': whatsapp_service.status()['message']}), 503
        
        success = whatsapp_service.send_message(contact, message)
        
        return jsonify({
            'success': success,
            'message': 'Message sent successfully' if success else 'Failed to send message',
            **({'error': whatsapp_service.last_error} if not success else {})
        }), 200 if success else 502
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'ai_service': 'ready' if ai_service.is_ready else 'not_configured',
        'whatsapp_service': whatsapp_service.status() if whatsapp_service else {
            'browser_open': False,
            'connected': False,
            'message': 'WhatsApp Web did not start. Check ChromeDriver in the app terminal.'
        }
    })


@app.route('/api/whatsapp/status', methods=['GET'])
def whatsapp_status():
    """Expose WhatsApp browser and login state to the web UI."""
    if not whatsapp_service:
        return jsonify({
            'browser_open': False,
            'connected': False,
            'message': 'WhatsApp Web did not start. Check ChromeDriver in the app terminal.'
        }), 503
    return jsonify(whatsapp_service.status())


def start_whatsapp_monitoring():
    """Start WhatsApp message monitoring in a separate thread."""
    global whatsapp_service
    
    try:
        whatsapp_service = WhatsAppService(message_callback=handle_new_message)
        
        if whatsapp_service.initialize():
            print("✅ WhatsApp service initialized successfully")
            whatsapp_service.monitor_messages(interval=2)
        else:
            print("⚠️  WhatsApp service initialization failed, but AI features are still available via web UI")
            whatsapp_service = None
    except Exception as e:
        print(f"⚠️  WhatsApp service error: {e}")
        print("   AI features are still available via web UI at http://localhost:5000")
        whatsapp_service = None


if __name__ == '__main__':
    # Start WhatsApp monitoring in background thread
    print(f"🚀 Starting WhatsApp AI Reply Assistant...")
    print(f"📱 Initializing WhatsApp service...")
    
    whatsapp_thread = threading.Thread(target=start_whatsapp_monitoring, daemon=True)
    whatsapp_thread.start()
    
    # Give WhatsApp a moment to initialize
    time.sleep(2)
    
    # Start Flask app
    print(f"\n{'='*60}")
    print(f"✅ Flask server starting on port {Config.PORT}")
    print(f"🌐 Access the web UI at: http://localhost:{Config.PORT}")
    print(f"\n💡 Features available:")
    print(f"   - Get AI reply suggestions")
    print(f"   - Translate Hindi/any language to English")
    print(f"   - Generate professional replies")
    if whatsapp_service:
        print("   - WhatsApp auto-monitoring (initializing; check logs for connection status)")
    else:
        print(f"   - WhatsApp auto-monitoring (not available - use web UI instead)")
    print(f"{'='*60}\n")
    
    # The WhatsApp WebDriver lives in a background thread and must not be
    # initialized twice by Flask's development reloader.
    app.run(host='0.0.0.0', port=Config.PORT, debug=Config.FLASK_DEBUG, use_reloader=False)

