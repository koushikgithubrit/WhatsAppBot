# WhatsApp AI Reply Assistant

An intelligent WhatsApp message assistant that suggests contextual replies using Google Gemini API. Supports multilingual input (Hindi, English, etc.) and generates professional English reply suggestions.

## Features

- 🤖 **AI-Powered Reply Suggestions**: Uses Gemini API to understand context and suggest appropriate replies
- 🌐 **Multilingual Support**: Type in Hindi or any language, get English reply suggestions
- 📱 **WhatsApp Integration**: Monitors incoming messages and provides reply suggestions
- ⌨️ **Smart Keyboard Interface**: Easy-to-use interface for selecting and sending replies
- 🚀 **DevOps Ready**: Containerized with Docker, CI/CD pipeline included

## Architecture

```
┌─────────────────┐
│  WhatsApp Web   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Message Monitor│
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│  AI Service     │◄─────│ Gemini API   │
│  (Gemini)       │      └──────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Reply Generator │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  UI/Keyboard    │
└─────────────────┘
```

## Technology Stack

- **Backend**: Python 3.11+
- **WhatsApp Integration**: `whatsapp-web.py` / `whatsapp-web.js`
- **AI/ML**: Google Gemini API
- **Containerization**: Docker & Docker Compose
- **CI/CD**: GitHub Actions
- **Frontend**: Flask (Web UI) or Browser Extension

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Google Gemini API Key
- WhatsApp Web access

### Installation

1. Clone the repository
2. Copy `.env.example` to `.env` and add your Gemini API key
3. Run with Docker:
   ```bash
   docker-compose up -d
   ```
4. Or run locally:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

## Configuration

See `config/` directory for configuration files.

## DevOps

- Docker containers for easy deployment
- GitHub Actions for CI/CD
- Environment-based configuration
- Health checks and monitoring

## License

MIT

